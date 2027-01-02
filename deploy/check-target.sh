#!/usr/bin/env bash
# Deploy job only: prove, before anything uploads, that DEPLOY_DIR on the FTPS server is the folder that
# https://informatico.ai/ actually serves. An FTP account rooted in the wrong folder (for example inside another
# site's public_html) lets an upload "succeed" while the live site stays unchanged; this stops that run first.
#
#   MODE=list   (dry runs)  read-only: the folder must exist and already hold informatico.css and index.html
#   MODE=probe  (real runs) the same, then upload one small file with a random token, fetch it back from the
#                           live site over HTTPS, and delete it again. Only a matching token lets the upload go on.
#
# Environment: DEPLOY_HOST, DEPLOY_USER, DEPLOY_PASSWORD (secrets), PORT, PROTOCOL, DIR, SITE_URL, MODE.
# The login reaches curl through standard input (a curl config line), never the command line or the log.
# The server name is a secret, so GitHub masks it wherever it would appear in this public repository's logs.
set -euo pipefail

: "${DEPLOY_HOST:?DEPLOY_HOST is not set}" "${DEPLOY_USER:?DEPLOY_USER is not set}"
: "${DEPLOY_PASSWORD:?DEPLOY_PASSWORD is not set}" "${DIR:?DIR is not set}" "${SITE_URL:?SITE_URL is not set}"
port="${PORT:-21}"
mode="${MODE:-list}"

scheme=ftp                                   # explicit FTPS (AUTH TLS on port 21), enforced by --ssl-reqd
[ "${PROTOCOL:-ftps}" = "ftps-legacy" ] && scheme=ftps   # implicit FTPS
base="$scheme://$DEPLOY_HOST:$port/${DIR#./}"

escape() { printf '%s' "$1" | sed -e 's/\\/\\\\/g' -e 's/"/\\"/g'; }
ftp() {
  printf 'user = "%s:%s"\n' "$(escape "$DEPLOY_USER")" "$(escape "$DEPLOY_PASSWORD")" |
    curl -K - -sS --ssl-reqd --connect-timeout 20 --max-time 120 "$@"
}

listing="$(ftp --list-only "$base")" || {
  echo "::error::Could not list DEPLOY_DIR on the server. Check that the folder exists relative to the FTPS login folder."
  exit 1
}
for f in informatico.css index.html; do
  if ! printf '%s\n' "$listing" | tr -d '\r' | grep -qx "$f"; then
    echo "::error::DEPLOY_DIR does not hold $f, so it is not the informatico.ai site folder. Nothing was uploaded."
    exit 1
  fi
done
echo "DEPLOY_DIR holds informatico.css and index.html."

if [ "$mode" != "probe" ]; then
  echo "Dry run: the round-trip check (upload a test file, read it back from the live site) is skipped."
  exit 0
fi

token="$(openssl rand -hex 16)"
name="deploy-check-${token:0:12}.txt"
probe="${RUNNER_TEMP:-/tmp}/$name"
printf '%s\n' "$token" > "$probe"

cleanup() {
  # "-DELE" runs after the listing, inside DEPLOY_DIR. A leftover test file holds only a random token.
  ftp --list-only -o /dev/null -Q "-DELE $name" "$base" || echo "::warning::Could not delete the test file $name on the server."
  rm -f "$probe"
}
ftp -T "$probe" "$base$name" || { echo "::error::Could not upload the test file into DEPLOY_DIR."; rm -f "$probe"; exit 1; }
trap cleanup EXIT

for attempt in 1 2 3 4 5; do
  got="$(curl -fsS --max-time 20 -H 'Cache-Control: no-cache' "${SITE_URL}${name}?t=${token}" 2>/dev/null | tr -d '\r\n' || true)"
  if [ "$got" = "$token" ]; then
    echo "The live site served the test file: DEPLOY_DIR is the folder visitors see."
    exit 0
  fi
  sleep 3
done
echo "::error::The live site did not serve the test file uploaded to DEPLOY_DIR, so this folder is not what visitors see. Nothing else was uploaded."
exit 1
