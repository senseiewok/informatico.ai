#!/usr/bin/env bash
# Deploy job only: let the upload verify the server certificate against a name it covers while the connection
# goes to the server's own address. The same method as deploy/deploy.ps1 (curl --resolve), done with /etc/hosts
# because the upload action has no --resolve setting.
#
#   DEPLOY_HOST        (secret)   a name the server certificate covers; the upload connects to this name
#   DEPLOY_CONNECT_TO  (secret in this repository; a variable in senseiewok/.ai) a name whose DNS answer is the server's address; empty = no mapping
#
# A shared server presents a wildcard certificate for the host's domain, not for the site's own domain.
# This adds one line "<ip> <DEPLOY_HOST>" to /etc/hosts on the runner (an ephemeral GitHub-hosted VM).
# The upload keeps security: strict, so the certificate is still fully verified against DEPLOY_HOST:
# a wrong or hijacked DNS answer for DEPLOY_CONNECT_TO points the connection at a server that cannot present
# a valid certificate for that name, and the upload stops before it sends the login.
#
# DEPLOY_HOST is a secret and is never printed; messages say "the certificate name" instead.
#
# Copied from senseiewok/.ai (deploy/map-cert-name.sh), where tests/test_map_cert_name.py covers it.
# Test mode: with DRY_HOSTS_FILE set, the line goes to that file instead of
# /etc/hosts, sudo is not used, and STUB_GETENT_OUTPUT (if set) stands in for the resolver's output.
set -euo pipefail

host="${DEPLOY_HOST:-}"
connect_to="${DEPLOY_CONNECT_TO:-}"

valid_name() {
  local n="$1"
  [ "${#n}" -ge 1 ] && [ "${#n}" -le 253 ] || return 1
  [[ "$n" =~ ^[A-Za-z0-9]([A-Za-z0-9.-]*[A-Za-z0-9])?$ ]] || return 1
  case "$n" in *..*) return 1 ;; esac
  return 0
}

# Public, routable IPv4 only: refuses this-network, private, shared (CGNAT), loopback, link-local,
# documentation, benchmarking, multicast and reserved ranges.
public_ipv4() {
  local ip="$1" a b c d
  [[ "$ip" =~ ^(0|[1-9][0-9]{0,2})\.(0|[1-9][0-9]{0,2})\.(0|[1-9][0-9]{0,2})\.(0|[1-9][0-9]{0,2})$ ]] || return 1
  a=${BASH_REMATCH[1]}; b=${BASH_REMATCH[2]}; c=${BASH_REMATCH[3]}; d=${BASH_REMATCH[4]}
  [ "$a" -le 255 ] && [ "$b" -le 255 ] && [ "$c" -le 255 ] && [ "$d" -le 255 ] || return 1
  [ "$a" -eq 0 ] && return 1                                   # 0.0.0.0/8
  [ "$a" -eq 10 ] && return 1                                  # 10.0.0.0/8
  [ "$a" -eq 100 ] && [ "$b" -ge 64 ] && [ "$b" -le 127 ] && return 1   # 100.64.0.0/10
  [ "$a" -eq 127 ] && return 1                                 # 127.0.0.0/8
  [ "$a" -eq 169 ] && [ "$b" -eq 254 ] && return 1             # 169.254.0.0/16
  [ "$a" -eq 172 ] && [ "$b" -ge 16 ] && [ "$b" -le 31 ] && return 1    # 172.16.0.0/12
  [ "$a" -eq 192 ] && [ "$b" -eq 0 ] && [ "$c" -eq 0 ] && return 1      # 192.0.0.0/24
  [ "$a" -eq 192 ] && [ "$b" -eq 0 ] && [ "$c" -eq 2 ] && return 1      # 192.0.2.0/24
  [ "$a" -eq 192 ] && [ "$b" -eq 168 ] && return 1             # 192.168.0.0/16
  [ "$a" -eq 198 ] && [ "$b" -ge 18 ] && [ "$b" -le 19 ] && return 1    # 198.18.0.0/15
  [ "$a" -eq 198 ] && [ "$b" -eq 51 ] && [ "$c" -eq 100 ] && return 1   # 198.51.100.0/24
  [ "$a" -eq 203 ] && [ "$b" -eq 0 ] && [ "$c" -eq 113 ] && return 1    # 203.0.113.0/24
  [ "$a" -ge 224 ] && return 1                                 # 224.0.0.0/4 multicast, 240.0.0.0/4 reserved
  return 0
}

resolve_first_ipv4() {
  if [ -n "${DRY_HOSTS_FILE:-}" ] && [ -n "${STUB_GETENT_OUTPUT+set}" ]; then
    printf '%s\n' "$STUB_GETENT_OUTPUT"
  else
    getent ahostsv4 "$1" || true
  fi | awk 'NR == 1 { print $1 }'
}

if [ -z "$host" ]; then
  echo "::error::The secret DEPLOY_HOST is not set."; exit 1
fi
if ! valid_name "$host"; then
  echo "::error::The secret DEPLOY_HOST is not a valid host name (letters, digits, dots and hyphens; at most 253 characters)."; exit 1
fi

if [ -z "$connect_to" ]; then
  echo "DEPLOY_CONNECT_TO is not set: no mapping; the upload connects to the certificate name as DNS answers it."
  exit 0
fi
if ! valid_name "$connect_to"; then
  echo "::error::The variable DEPLOY_CONNECT_TO is not a valid host name (letters, digits, dots and hyphens; at most 253 characters)."; exit 1
fi
if [ "${connect_to,,}" = "${host,,}" ]; then
  echo "DEPLOY_CONNECT_TO is the certificate name itself: no mapping needed."
  exit 0
fi

ip="$(resolve_first_ipv4 "$connect_to")"
if [ -z "$ip" ]; then
  echo "::error::DEPLOY_CONNECT_TO has no IPv4 address in DNS."; exit 1
fi
if ! [[ "$ip" =~ ^[0-9]{1,3}(\.[0-9]{1,3}){3}$ ]]; then
  echo "::error::The DNS answer for DEPLOY_CONNECT_TO is not an IPv4 address."; exit 1
fi
if ! public_ipv4 "$ip"; then
  echo "::error::DEPLOY_CONNECT_TO does not resolve to a public IPv4 address; refusing to map."; exit 1
fi

# This repository is public, so its Actions logs are too: keep the server's address out of them.
if [ -z "${DRY_HOSTS_FILE:-}" ]; then echo "::add-mask::$ip"; fi

line="$ip $host"
if [ -n "${DRY_HOSTS_FILE:-}" ]; then
  printf '%s\n' "$line" >> "$DRY_HOSTS_FILE"
else
  printf '%s\n' "$line" | sudo tee -a /etc/hosts > /dev/null
fi
echo "Mapped the certificate name to the address of DEPLOY_CONNECT_TO. The certificate is still verified against the certificate name."
