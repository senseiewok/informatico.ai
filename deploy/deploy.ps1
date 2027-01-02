#!/usr/bin/env pwsh
<#
.SYNOPSIS
  Upload the standalone informatico.ai website (../src) to its sibling cPanel document root (/informatico.ai)
  over an encrypted FTPS connection using Windows' curl.exe.

.DESCRIPTION
  Run this yourself. The server, username, certificate domain, remoteDir and port come from deploy.local.json
  next to this script (a local file that git ignores; copy deploy.local.example.json and fill it in once), or from
  parameters, or from the DEPLOY_* environment variables, or are asked for. The password is asked for every
  time and never stored. There is no default server in this script. An unencrypted connection is never used,
  and the server certificate is fully checked.

  By default -RemoteDir is "informatico.ai", so when FTPS logs into cPanel home (/), src/* is uploaded into
   the standalone sibling document root /informatico.ai (never into /public_html).

  Use -DryRun first: it logs in and shows everything, but uploads nothing.

  FTP account: use one whose home directory is the domain's cPanel Document Root (cPanel > Domains shows
  /informatico.ai). When you create it under cPanel > FTP Accounts, clear the suggested "public_html/<login>"
  and enter just "informatico.ai". The script then sees informatico.css in the login folder and uploads there.
  An account rooted inside public_html (another site's document root) lands every file in public_html/informatico.ai,
  which the web serves under that other site's domain, not informatico.ai: each run reports success while the
  site stays unchanged, and the next run finds the same files "changed" again. Check the "Upload target" line:
  it should read "/ (your login folder)".

.EXAMPLE
  ./deploy.ps1 -DryRun
  ./deploy.ps1
#>
[CmdletBinding()]
param(
    [string] $Server = $env:DEPLOY_SERVER,
    [string] $User = $env:DEPLOY_USER,
    # Sibling folder on the server relative to the FTPS login home folder. Defaults to "informatico.ai".
    [string] $RemoteDir = 'informatico.ai',
    [int] $Port = 21,
    [string] $SiteUrl = 'https://informatico.ai',
    # The domain named by the server's certificate (the part after the first dot of its name). No default; asked for if not given.
    [string] $ServerCertDomain = $env:DEPLOY_CERT_DOMAIN,
    [switch] $DryRun,
    [switch] $Force,
    # Re-verify every file against the live site over HTTPS/FTPS instead of trusting deploy-manifest.local.json, while still skipping identical live files.
    [switch] $IgnoreManifest
)

$ErrorActionPreference = 'Stop'
$DeployUserAgent = 'SenseiEwokCFLab/0.1 (informatico-deploy-sync; +https://github.com/senseiewok)'
# Settings that are not secret live in a local, git-ignored file, so only the password has to be typed. Parameters and the environment win over it.
$localFile = Join-Path $PSScriptRoot 'deploy.local.json'
$local = $null
if (Test-Path -LiteralPath $localFile) {
    try { $local = Get-Content -Raw -LiteralPath $localFile | ConvertFrom-Json } catch { throw "deploy.local.json is not valid JSON: $($_.Exception.Message)" }
    if (-not $Server -and $local.server) { $Server = [string]$local.server }
    if (-not $User -and $local.user) { $User = [string]$local.user }
    if (-not $ServerCertDomain -and $local.certDomain) { $ServerCertDomain = [string]$local.certDomain }
    if (-not $PSBoundParameters.ContainsKey('RemoteDir') -and $local.PSObject.Properties['remoteDir'] -and $null -ne $local.remoteDir) {
        $RemoteDir = [string]$local.remoteDir
    }
    if (-not $PSBoundParameters.ContainsKey('Port') -and $local.port) { $Port = [int]$local.port }
}
$curlExe = (Get-Command curl.exe -ErrorAction SilentlyContinue).Source
if (-not $curlExe) { throw 'curl.exe not found. It ships with Windows 10/11 in C:\Windows\System32.' }
$repoRoot = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$gitExe = (Get-Command git -ErrorAction SilentlyContinue).Source
if ($gitExe) {
    $curBranch = (& $gitExe -C $repoRoot rev-parse --abbrev-ref HEAD 2>$null)
    if ($curBranch -eq 'main') {
        $beforeHash = try { (Get-FileHash -LiteralPath $PSCommandPath -Algorithm SHA256).Hash } catch { '' }
        Write-Host 'Syncing local main checkout with GitHub (git pull --ff-only --autostash origin main)...' -ForegroundColor Cyan
        & $gitExe -C $repoRoot pull --ff-only --autostash origin main | Out-Host
        $afterHash = try { (Get-FileHash -LiteralPath $PSCommandPath -Algorithm SHA256).Hash } catch { '' }
        if ($beforeHash -and $afterHash -and ($beforeHash -ne $afterHash)) {
            Write-Host 'deploy.ps1 was updated by git pull -- restarting with the updated script...' -ForegroundColor Cyan
            & $PSCommandPath @PSBoundParameters
            return
        }
    }
}
$src = (Resolve-Path (Join-Path $PSScriptRoot '..\src')).Path

# Only web assets go live; backups, hidden files and anything unexpected stay local. Keep in step with deploy/check_upload.py.
$allowed = '.html', '.css', '.js', '.mjs', '.webp', '.avif', '.png', '.jpg', '.jpeg', '.gif', '.svg', '.ico',
    '.txt', '.xml', '.json', '.webmanifest', '.woff', '.woff2', '.csv', '.tsv', '.mp3', '.webm', '.md',
    '.glb', '.3mf', '.step', '.stp', '.dxf'
$textExts = '.html', '.css', '.js', '.mjs', '.svg', '.txt', '.xml', '.json', '.webmanifest', '.csv', '.tsv', '.md', '.step', '.stp', '.dxf'
$all = @(Get-ChildItem $src -Recurse -File)
# A settings or login file is never site content, even though .json is allowed (the same names deploy/check_upload.py refuses).
$settingsNames = 'credentials.json', 'auth.json', 'sftp.json', 'deploy.local.json'
$files = @($all | Where-Object {
    $_.Extension.ToLowerInvariant() -in $allowed -and
    $_.FullName.Substring($src.Length) -notmatch '[\\/]\.' -and
    $_.Name.ToLowerInvariant() -notin $settingsNames -and
    $_.Name -notlike 'sftp*.json' -and
    $_.Name -notlike '*.local.json' -and
    -not $_.LinkType
})
$skipped = @($all | Where-Object { $_.FullName -notin $files.FullName })
if (-not $files) { throw "No web files found in $src." }

if (-not $Server) { $Server = Read-Host 'Server' }
if (-not $User) { $User = Read-Host 'Username' }
if (-not $ServerCertDomain) { $ServerCertDomain = Read-Host 'Certificate domain (the part of the server certificate name after its first dot; put it in deploy.local.json to stop being asked)' }
if (-not ($Server -and $User -and $ServerCertDomain)) { throw 'The server, username and certificate domain are all needed.' }
if ($Server -notmatch '\A[A-Za-z0-9](?:[A-Za-z0-9.\-]*[A-Za-z0-9])?\z') { throw "Invalid server hostname '$Server'." }
if ($ServerCertDomain -notmatch '\A[A-Za-z0-9](?:[A-Za-z0-9.\-]*[A-Za-z0-9])?\z') { throw "Invalid certificate domain '$ServerCertDomain'." }
if ($Port -lt 1 -or $Port -gt 65535) { throw "Invalid port '$Port'." }
if ($RemoteDir -and ($RemoteDir -notmatch '\A[A-Za-z0-9._][A-Za-z0-9._/\-]*\z' -or $RemoteDir -match '(^|/)\.\.(/|$)')) {
    throw "Invalid RemoteDir '$RemoteDir'."
}
$securePassword = Read-Host 'Password (not shown, not saved)' -AsSecureString

# Connect to the host's IP, but validate the certificate against a name it actually covers.
if ($Server -like "*.$ServerCertDomain") { $certHost = $Server; $resolve = @() }
else {
    try { $ip = (Resolve-DnsName $Server -Type A -ErrorAction Stop | Where-Object Type -eq 'A' | Select-Object -First 1).IPAddress }
    catch { throw "Server not found: '$Server' doesn't exist in DNS." }
    $certHost = "informatico.$ServerCertDomain"
    $resolve = @('--resolve', "$($certHost):$($Port):$ip")
}
$baseUrl = "ftp://$($certHost):$Port"

# The password reaches curl through standard input (a curl config line), never the command line.
# Written as raw UTF-8 bytes: Windows PowerShell 5.1 would otherwise prefix piped text with a
# byte-order mark, which curl rejects as an unknown option.
function ConvertTo-ProcessArgument([string] $a) {
    if ($a -notmatch '[\s"]') { return $a }
    '"' + ($a -replace '(\\*)"', '$1$1\"' -replace '(\\+)$', '$1$1') + '"'
}

function Invoke-Curl([string[]] $curlArgs) {
    $plain = [System.Net.NetworkCredential]::new('', $securePassword).Password
    $escape = { param($s) $s.Replace('\', '\\').Replace('"', '\"') }
    $config = 'user = "' + (& $escape $User) + ':' + (& $escape $plain) + '"' + "`n"
    # Pin FTPS to TLS 1.2 (--tlsv1.2 --tls-max 1.2) so Windows Schannel avoids TLS 1.3 NewSessionTicket /
    # data-channel close_notify races that trigger spurious Pure-FTPd 451 (curl exit 18) after file write.
    $common = @('-K', '-', '-sS', '--ssl-reqd', '--tlsv1.2', '--tls-max', '1.2', '--ssl-revoke-best-effort', '--connect-timeout', '20', '--max-time', '600') + $resolve
    $psi = [System.Diagnostics.ProcessStartInfo]::new($curlExe)
    $psi.Arguments = (@($common + $curlArgs) | ForEach-Object { ConvertTo-ProcessArgument $_ }) -join ' '
    $psi.UseShellExecute = $false
    $psi.RedirectStandardInput = $true; $psi.RedirectStandardOutput = $true; $psi.RedirectStandardError = $true
    $noBom = [System.Text.UTF8Encoding]::new($false)
    $savedInputEncoding = $null
    if ($psi.PSObject.Properties['StandardInputEncoding']) { $psi.StandardInputEncoding = $noBom }
    else { try { $savedInputEncoding = [Console]::InputEncoding; [Console]::InputEncoding = $noBom } catch { } }
    try { $proc = [System.Diagnostics.Process]::Start($psi) }
    finally { if ($savedInputEncoding) { try { [Console]::InputEncoding = $savedInputEncoding } catch { } } }
    $bytes = [System.Text.UTF8Encoding]::new($false).GetBytes($config)
    $proc.StandardInput.BaseStream.Write($bytes, 0, $bytes.Length)
    $proc.StandardInput.Close()
    $plain = $null; $config = $null; $bytes = $null
    $stdout = $proc.StandardOutput.ReadToEndAsync(); $stderr = $proc.StandardError.ReadToEndAsync()
    $proc.WaitForExit()
    $lines = @(($stdout.Result + "`n" + $stderr.Result) -split "`r?`n" | Where-Object { $_ })
    [pscustomobject]@{ Code = $proc.ExitCode; Output = $lines }
}

function Get-CurlError($result) {
    $detail = ($result.Output -join ' ').Trim()
    switch ($result.Code) {
        67 { "Login refused: the username or password is wrong. Type the password rather than pasting it. After several failures the host may block your address for a while; reset the password in the hosting control panel instead of retrying." }
        6 { "Server not found: $detail" }
        { $_ -in 35, 60 } { "Secure connection failed: $detail`nThe server's certificate didn't match $ServerCertDomain. If the site moved, pass the new domain with -ServerCertDomain." }
        { $_ -in 7, 28 } { "Connection timed out or was refused: $detail`nIf the login worked, the second (data) connection may be blocked by a firewall or VPN." }
        default { "curl failed (exit $($result.Code)): $detail" }
    }
}

function ConvertTo-UrlPath([string] $path) {
    ($path -split '/' | Where-Object { $_ } | ForEach-Object { [Uri]::EscapeDataString($_) }) -join '/'
}

# 1. Log in and look around.
$list = Invoke-Curl @('--list-only', "$baseUrl/")
if ($list.Code -ne 0) { throw (Get-CurlError $list) }
$root = @($list.Output | Where-Object { $_ -and $_ -notmatch '^curl:' } | ForEach-Object { ($_.Trim() -replace '^\./', '') })
if (-not $PSBoundParameters.ContainsKey('RemoteDir') -and $RemoteDir -eq 'informatico.ai') {
    # If an FTPS sub-account is already chrooted directly inside /informatico.ai (no informatico.ai subfolder, informatico.css at login root), upload to login root.
    if (($root -notcontains 'informatico.ai') -and ($root -contains 'informatico.css' -and $root -contains 'index.html')) {
        $RemoteDir = ''
    }
}
$remoteLabel = if ($RemoteDir) { "/$RemoteDir" } else { '/ (your login folder)' }

function Get-LiveFileUrl([string] $baseSiteUrl, [string] $relPath) {
    return "$baseSiteUrl/$($relPath)"
}

$sha256Engine = [System.Security.Cryptography.SHA256]::Create()
function Get-NormalizedBytesSha256([byte[]] $rawBytes, [bool] $isText) {
    $normBytes = $rawBytes
    if ($isText -and $rawBytes.Length -gt 0) {
        $normStr = [System.Text.Encoding]::UTF8.GetString($rawBytes).Replace("`r`n", "`n")
        $normBytes = [System.Text.Encoding]::UTF8.GetBytes($normStr)
    }
    $hashBytes = $sha256Engine.ComputeHash($normBytes)
    return ([System.BitConverter]::ToString($hashBytes).Replace('-', '').ToLowerInvariant())
}

$manifestFile = Join-Path $PSScriptRoot 'deploy-manifest.local.json'
function Save-DeployManifestAtomic([hashtable] $entriesMap) {
    if ($DryRun) { return }
    $orderedFiles = [ordered]@{}
    foreach ($k in ($entriesMap.Keys | Sort-Object)) {
        $orderedFiles[$k] = $entriesMap[$k]
    }
    $payload = [ordered]@{
        version   = 1
        siteUrl   = $SiteUrl.TrimEnd('/')
        server    = $Server
        port      = $Port
        user      = $User
        remoteDir = $RemoteDir
        updatedAt = [DateTime]::UtcNow.ToString('o')
        files     = $orderedFiles
    }
    $jsonText = ($payload | ConvertTo-Json -Depth 6) + "`n"
    # Keep .local.json suffix in the same directory as $manifestFile so .gitignore (*.local.json) and check_upload.py block it even on crash.
    $tmpPath = Join-Path (Split-Path -Parent $manifestFile) "deploy-manifest.$PID.tmp.local.json"
    $utf8NoBom = [System.Text.UTF8Encoding]::new($false)
    try {
        [System.IO.File]::WriteAllText($tmpPath, $jsonText, $utf8NoBom)
        Move-Item -LiteralPath $tmpPath -Destination $manifestFile -Force
    } finally {
        if (Test-Path -LiteralPath $tmpPath) {
            Remove-Item -LiteralPath $tmpPath -Force -ErrorAction SilentlyContinue
        }
    }
}

function Read-DeployManifestEntries($loadedObj, [hashtable] $knownLocalHashes) {
    $parsedEntries = @{}
    if (-not $loadedObj -or -not $loadedObj.files) { return $parsedEntries }
    foreach ($prop in $loadedObj.files.PSObject.Properties) {
        $relKey = [string]$prop.Name
        $recHash = if ($prop.Value -and $prop.Value.sha256) { ([string]$prop.Value.sha256).ToLowerInvariant() } else { '' }
        $rawUtc = if ($prop.Value) { $prop.Value.updatedUtc } else { $null }
        $recTime = if ($rawUtc -is [DateTime]) {
            $rawUtc.ToUniversalTime().ToString('o')
        } elseif ($rawUtc -is [DateTimeOffset]) {
            $rawUtc.UtcDateTime.ToString('o')
        } elseif ($rawUtc) {
            [string]$rawUtc
        } else {
            ''
        }
        if ($knownLocalHashes.ContainsKey($relKey) -and $recHash -cmatch '\A[0-9a-f]{64}\z') {
            $parsedEntries[$relKey] = [ordered]@{ sha256 = $recHash; updatedUtc = $recTime }
        }
    }
    return $parsedEntries
}

function Select-UnverifiedCandidateFiles([object[]] $candidateFiles, [string] $srcRoot, [hashtable] $verifiedMap, [hashtable] $localHashes) {
    return @($candidateFiles | Where-Object {
        $r = $_.FullName.Substring($srcRoot.Length + 1) -replace '\\', '/'
        -not ($verifiedMap.ContainsKey($r) -and ($verifiedMap[$r].sha256 -ceq $localHashes[$r]))
    })
}

function Get-DeploySortRank([string] $relPath) {
    if ($relPath -in @('styles.css', 'informatico.css', 'timegravity.css', 'informatico.js')) { return -1 }
    if ($relPath -match '^modules/') { return 0 }
    if ($relPath -notmatch '/') { return 1 }
    if ($relPath -match '\.html$') { return 2 }
    if ($relPath -match '^(audio|plates)/') { return 4 }
    return 3
}

# Compute local normalized SHA-256 hashes once across src/ (<0.4s for 1,143 files) and prune stale manifest paths.
$localHashByRel = @{}
$localIsTextByRel = @{}
foreach ($f in $files) {
    $rel = $f.FullName.Substring($src.Length + 1) -replace '\\', '/'
    $isTxt = $f.Extension.ToLowerInvariant() -in $textExts
    $localIsTextByRel[$rel] = $isTxt
    $localHashByRel[$rel] = Get-NormalizedBytesSha256 ([System.IO.File]::ReadAllBytes($f.FullName)) $isTxt
}

$manifestMap = @{}
$trustedManifestMap = @{}
if (-not $Force -and -not $IgnoreManifest -and $SiteUrl -and (Test-Path -LiteralPath $manifestFile)) {
    try {
        $loadedManifest = Get-Content -Raw -LiteralPath $manifestFile | ConvertFrom-Json
        $scopeMatches = (
            $loadedManifest -and
            $loadedManifest.version -eq 1 -and
            ([string]$loadedManifest.siteUrl -ceq $SiteUrl.TrimEnd('/')) -and
            ([string]$loadedManifest.server -ceq $Server) -and
            ([int]$loadedManifest.port -eq $Port) -and
            ([string]$loadedManifest.user -ceq $User) -and
            ([string]$loadedManifest.remoteDir -ceq $RemoteDir) -and
            $loadedManifest.files
        )
        if ($scopeMatches) {
            $manifestMap = Read-DeployManifestEntries $loadedManifest $localHashByRel
        }
    } catch {
        Write-Warning "deploy-manifest.local.json could not be parsed; rebuilding via live site check."
        $manifestMap = @{}
    }
}

# Validate live canaries before trusting local manifest entries so server rollbacks or manual edits are caught.
if ($manifestMap.Count -gt 0 -and $SiteUrl) {
    $canaryCandidates = [System.Collections.Generic.List[string]]::new()
    foreach ($fixedCanary in @('index.html', 'informatico.css', 'modules/contents-index.mjs', 'modules/folio-router.mjs')) {
        if ($manifestMap.ContainsKey($fixedCanary) -and -not $canaryCandidates.Contains($fixedCanary)) {
            $canaryCandidates.Add($fixedCanary)
        }
    }
    $recentTracked = @(
        $manifestMap.GetEnumerator() |
        Where-Object { -not $_.Key.EndsWith('.md') } |
        Sort-Object { $_.Value.updatedUtc } -Descending |
        Select-Object -First 2
    )
    foreach ($rt in $recentTracked) {
        if (-not $canaryCandidates.Contains($rt.Key)) { $canaryCandidates.Add($rt.Key) }
    }
    $canariesOk = ($canaryCandidates.Count -gt 0)
    if (-not $canariesOk) {
        Write-Host "Local deploy manifest has no HTTP-verifiable canaries -- running full live verification." -ForegroundColor Yellow
    } else {
        try {
            Add-Type -AssemblyName System.Net.Http -ErrorAction SilentlyContinue
            $hcCanary = [System.Net.Http.HttpClient]::new()
            try {
                $hcCanary.Timeout = [TimeSpan]::FromSeconds(15)
                $hcCanary.DefaultRequestHeaders.CacheControl = [System.Net.Http.Headers.CacheControlHeaderValue]::Parse('no-cache, no-store')
                $hcCanary.DefaultRequestHeaders.UserAgent.ParseAdd($DeployUserAgent)
                $baseSiteUrl = $SiteUrl.TrimEnd('/')
                $canaryBust = [Guid]::NewGuid().ToString('N')
                foreach ($cRel in $canaryCandidates) {
                    try {
                        $canaryLiveUrl = Get-LiveFileUrl $baseSiteUrl $cRel
                        $cBytes = $hcCanary.GetByteArrayAsync("$($canaryLiveUrl)?nocache=$canaryBust").GetAwaiter().GetResult()
                        $cLiveHash = Get-NormalizedBytesSha256 $cBytes ([bool]$localIsTextByRel[$cRel])
                        if ($cLiveHash -cne $manifestMap[$cRel].sha256) {
                            Write-Host "Live canary '$cRel' differs from local deploy manifest -- running full live verification." -ForegroundColor Yellow
                            $canariesOk = $false
                            break
                        }
                    } catch {
                        Write-Host "Live canary '$cRel' check failed ($($_.Exception.Message)) -- running full live verification." -ForegroundColor Yellow
                        $canariesOk = $false
                        break
                    }
                }
            } finally {
                $hcCanary.Dispose()
            }
        } catch {
            Write-Host "Could not initialize HTTP canary client ($($_.Exception.Message)) -- running full live verification." -ForegroundColor Yellow
            $canariesOk = $false
        }
    }
    if ($canariesOk) {
        $trustedManifestMap = $manifestMap
    } else {
        $manifestMap = @{}
    }
}

# Skip files matching verified local manifest immediately (0 HTTP calls), then probe remaining candidates in gentle batches of 8 with ?nocache=.
$unchangedCount = 0
$manifestSkippedCount = 0
$verifiedLiveMap = @{}
foreach ($kv in $trustedManifestMap.GetEnumerator()) {
    $verifiedLiveMap[$kv.Key] = $kv.Value
}
if (-not $Force -and $SiteUrl) {
    $filesToProbe = @()
    foreach ($f in $files) {
        $rel = $f.FullName.Substring($src.Length + 1) -replace '\\', '/'
        if ($trustedManifestMap.ContainsKey($rel) -and ($trustedManifestMap[$rel].sha256 -ceq $localHashByRel[$rel])) {
            $unchangedCount++
            $manifestSkippedCount++
        } else {
            $filesToProbe += $f
        }
    }
    if ($filesToProbe.Count -gt 0) {
        try {
            Add-Type -AssemblyName System.Net.Http -ErrorAction SilentlyContinue
            [System.Net.ServicePointManager]::DefaultConnectionLimit = 16
            $httpClient = [System.Net.Http.HttpClient]::new()
            try {
                $httpClient.Timeout = [TimeSpan]::FromSeconds(30)
                $httpClient.DefaultRequestHeaders.CacheControl = [System.Net.Http.Headers.CacheControlHeaderValue]::Parse('no-cache, no-store')
                $httpClient.DefaultRequestHeaders.UserAgent.ParseAdd($DeployUserAgent)
                $baseSiteUrl = $SiteUrl.TrimEnd('/')
                $probeBust = [Guid]::NewGuid().ToString('N')
                $changedFiles = @()
                Write-Host "Comparing $($filesToProbe.Count) candidate file(s) against live site ($manifestSkippedCount skipped via verified local manifest)..." -ForegroundColor Cyan
                for ($i = 0; $i -lt $filesToProbe.Count; $i += 8) {
                    $end = [Math]::Min($i + 7, $filesToProbe.Count - 1)
                    $batch = @($filesToProbe[$i..$end])
                    $probes = @($batch | ForEach-Object {
                        $rel = $_.FullName.Substring($src.Length + 1) -replace '\\', '/'
                        $liveUrl = Get-LiveFileUrl $baseSiteUrl $rel
                        $isMd = $_.Extension.ToLowerInvariant() -eq '.md'
                        [pscustomobject]@{
                            File = $_
                            Rel  = $rel
                            Url  = $liveUrl
                            IsMd = $isMd
                            Task = if ($isMd) { $null } else { $httpClient.GetByteArrayAsync("$($liveUrl)?nocache=$probeBust") }
                        }
                    })
                    foreach ($p in $probes) {
                        $localHash = $localHashByRel[$p.Rel]
                        $isTxt = [bool]$localIsTextByRel[$p.Rel]
                        $same = $false
                        $lastProbeErr = $null
                        if (-not $p.IsMd) {
                            for ($try = 1; $try -le 3 -and -not $same; $try++) {
                                try {
                                    $retryBust = if ($try -eq 1) { $probeBust } else { [Guid]::NewGuid().ToString('N') }
                                    $remoteBytes = if ($try -eq 1) { $p.Task.GetAwaiter().GetResult() } else { $httpClient.GetByteArrayAsync("$($p.Url)?nocache=$retryBust").GetAwaiter().GetResult() }
                                    $remoteHash = Get-NormalizedBytesSha256 $remoteBytes $isTxt
                                    $same = ($localHash -ceq $remoteHash)
                                    $lastProbeErr = $null
                                    break
                                } catch {
                                    $lastProbeErr = $_.Exception.Message
                                    if ($lastProbeErr -match '\b404\b') {
                                        $lastProbeErr = $null
                                        break
                                    }
                                    if ($try -lt 3) { Start-Sleep -Milliseconds (400 * $try) }
                                }
                            }
                            if (-not $same -and $lastProbeErr) {
                                Write-Host "  [probe note: live check for $($p.Rel) failed after 3 tries ($lastProbeErr); queuing for FTPS upload]" -ForegroundColor Yellow
                            }
                        } else {
                            # Apache .htaccess blocks .md over HTTP (404/403); verify directly over FTPS when manifest misses.
                            $mdRemote = ConvertTo-UrlPath ((@($RemoteDir, $p.Rel) | Where-Object { $_ }) -join '/')
                            $tmpMd = [System.IO.Path]::GetTempFileName()
                            try {
                                $ftpsMd = Invoke-Curl @('-o', $tmpMd, "$baseUrl/$mdRemote")
                                if ($ftpsMd.Code -eq 0 -and (Test-Path -LiteralPath $tmpMd)) {
                                    $ftpsBytes = [System.IO.File]::ReadAllBytes($tmpMd)
                                    $same = ($localHash -ceq (Get-NormalizedBytesSha256 $ftpsBytes $true))
                                }
                            } catch {
                            } finally {
                                Remove-Item -LiteralPath $tmpMd -Force -ErrorAction SilentlyContinue
                            }
                        }
                        if ($same) {
                            $unchangedCount++
                            $verifiedLiveMap[$p.Rel] = [ordered]@{ sha256 = $localHash; updatedUtc = [DateTime]::UtcNow.ToString('o') }
                        } else {
                            $changedFiles += $p.File
                        }
                    }
                }
                $files = $changedFiles
            } finally {
                $httpClient.Dispose()
            }
        } catch {
            # If live HTTP probe fails mid-run or before initial cutover, keep only hash-matching verified files skipped and queue all remaining candidates.
            $files = Select-UnverifiedCandidateFiles $filesToProbe $src $verifiedLiveMap $localHashByRel
            $unchangedCount = $localHashByRel.Count - $files.Count
        }
    } else {
        $files = @()
    }
}

# Prioritize core styles/scripts, ES modules (such as contents-index.mjs & folio-router.mjs before HTML pages that import them), root index/404/SEO files, and subpage HTML before heavy media/3D artifacts.
$files = @($files | Sort-Object @{ Expression = {
    $r = $_.FullName.Substring($src.Length + 1) -replace '\\', '/'
    Get-DeploySortRank $r
}}, @{ Expression = { $_.FullName } })

''
"Connected to $Server as $User (encrypted, certificate verified as $certHost)."
"Login folder contains: $(($root | Sort-Object) -join ', ')"
"Upload target: $remoteLabel"
if ($unchangedCount -gt 0) {
    $liveVerifiedNow = $unchangedCount - $manifestSkippedCount
    "Already up to date on live site: $unchangedCount file(s) ($manifestSkippedCount via local manifest + canary check, $liveVerifiedNow verified live; pass -IgnoreManifest to re-probe all or -Force to re-upload all)."
}
''
if ($files.Count -eq 0) {
    if (-not $DryRun -and $verifiedLiveMap.Count -gt 0) {
        Save-DeployManifestAtomic $verifiedLiveMap
    }
    'All web files on the live site already match local src/. Nothing to upload.'
    return
}
"Will publish $($files.Count) changed/new file(s) via FTPS upload to $($remoteLabel):"
$files | ForEach-Object { "  {0,10:N0}  {1}" -f $_.Length, $_.FullName.Substring($src.Length + 1) }
if ($skipped) {
    'Skipped (stay local):'
    $skipped | ForEach-Object { "  $($_.FullName.Substring($src.Length + 1))" }
}
''

if ($DryRun) { 'Dry run: nothing was uploaded.'; return }
if ((Read-Host 'Type DEPLOY to upload to the live site') -cne 'DEPLOY') { 'Cancelled; nothing was uploaded.'; return }
if ($verifiedLiveMap.Count -gt 0) {
    Save-DeployManifestAtomic $verifiedLiveMap
}

function Test-LiveFileUploaded($fileInfo, [string] $relPath, [string] $remoteUrlPath = '') {
    $localBytes = [System.IO.File]::ReadAllBytes($fileInfo.FullName)
    if ($SiteUrl) {
        try {
            Add-Type -AssemblyName System.Net.Http -ErrorAction SilentlyContinue
            $hc = [System.Net.Http.HttpClient]::new()
            try {
                $hc.Timeout = [TimeSpan]::FromSeconds(12)
                $hc.DefaultRequestHeaders.CacheControl = [System.Net.Http.Headers.CacheControlHeaderValue]::Parse('no-cache, no-store')
                $hc.DefaultRequestHeaders.UserAgent.ParseAdd($DeployUserAgent)
                $baseSiteUrl = $SiteUrl.TrimEnd('/')
                for ($checkTry = 1; $checkTry -le 2; $checkTry++) {
                    try {
                        $bust = [Guid]::NewGuid().ToString('N')
                        $liveUrl = Get-LiveFileUrl $baseSiteUrl $relPath
                        # Must wrap $($liveUrl) before '?' because '?' is a valid variable-name character in PowerShell!
                        $remoteBytes = $hc.GetByteArrayAsync("$($liveUrl)?nocache=$bust").GetAwaiter().GetResult()
                        if ($localBytes.Length -eq $remoteBytes.Length -and [System.Linq.Enumerable]::SequenceEqual([byte[]]$localBytes, [byte[]]$remoteBytes)) {
                            return $true
                        }
                        if ($fileInfo.Extension.ToLowerInvariant() -in $textExts) {
                            $locStr = [System.Text.Encoding]::UTF8.GetString($localBytes).Replace("`r`n", "`n")
                            $remStr = [System.Text.Encoding]::UTF8.GetString($remoteBytes).Replace("`r`n", "`n")
                            if ($locStr -ceq $remStr) { return $true }
                        }
                    } catch {
                    }
                    if ($checkTry -lt 2) { Start-Sleep -Milliseconds 1500 }
                }
            } finally {
                $hc.Dispose()
            }
        } catch {
        }
    }
    if ($remoteUrlPath) {
        $tmpVerify = [System.IO.Path]::GetTempFileName()
        try {
            $ftpsCheck = Invoke-Curl @('-o', $tmpVerify, "$baseUrl/$remoteUrlPath")
            if ($ftpsCheck.Code -eq 0 -and (Test-Path -LiteralPath $tmpVerify)) {
                $ftpsBytes = [System.IO.File]::ReadAllBytes($tmpVerify)
                if ($localBytes.Length -eq $ftpsBytes.Length -and [System.Linq.Enumerable]::SequenceEqual([byte[]]$localBytes, [byte[]]$ftpsBytes)) {
                    return $true
                }
            }
        } catch {
        } finally {
            Remove-Item -LiteralPath $tmpVerify -Force -ErrorAction SilentlyContinue
        }
    }
    return $false
}

# 2. Upload files one file per curl invocation (avoids Windows Schannel FTPS multi-transfer truncation)
#    with gentle inter-file pacing, live HTTPS + FTPS byte-for-byte verification when Pure-FTPd emits a
#    spurious post-write 451 (curl exit 18) on data-channel teardown, and PASV/rate-limited retries.
$totalToPublish = $files.Count
$uploaded = 0
foreach ($f in $files) {
    if ($uploaded -gt 0) {
        if (($uploaded % 60) -eq 0) {
            Start-Sleep -Seconds 15
        } elseif (($uploaded % 12) -eq 0) {
            Start-Sleep -Seconds 6
        } else {
            Start-Sleep -Milliseconds 700
        }
    }
    $rel = $f.FullName.Substring($src.Length + 1) -replace '\\', '/'
    $remote = ConvertTo-UrlPath ((@($RemoteDir, $rel) | Where-Object { $_ }) -join '/')
    $ok = $false
    $lastRes = $null
    for ($attempt = 1; $attempt -le 7; $attempt++) {
        $extraFlags = if ($attempt -ge 2) { @('--disable-epsv', '--limit-rate', '256k') } else { @() }
        $lastRes = Invoke-Curl ($extraFlags + @('--ftp-create-dirs', '-T', $f.FullName, "$baseUrl/$remote"))
        if ($lastRes.Code -eq 0) {
            $ok = $true
            break
        }
        Start-Sleep -Milliseconds 1500
        if (Test-LiveFileUploaded $f $rel $remote) {
            Write-Host "  [FTPS teardown 451 on $rel, but live HTTPS byte-for-byte check passed -- continuing]" -ForegroundColor Cyan
            $ok = $true
            break
        }
        $waitSec = [Math]::Min(60, 6 * $attempt * $attempt)
        Write-Host "  [FTPS rate-limit/451 on $rel (attempt $attempt/7) -- cooling down ${waitSec}s before retry...]" -ForegroundColor Yellow
        Start-Sleep -Seconds $waitSec
    }
    if (-not $ok) { throw "Upload of $rel failed after $uploaded file(s): $(Get-CurlError $lastRes). Re-run ./deploy/deploy.ps1 to resume from file $($uploaded + 1) (already-uploaded files are skipped automatically)." }
    $verifiedLiveMap[$rel] = [ordered]@{ sha256 = $localHashByRel[$rel]; updatedUtc = [DateTime]::UtcNow.ToString('o') }
    Save-DeployManifestAtomic $verifiedLiveMap
    $uploaded++
    "  uploaded $rel"
}
"Uploaded $uploaded of $totalToPublish file(s) to $remoteLabel."

# 3. Check the live site actually serves the new page.
# Compare the live homepage with local src/index.html as UTF-8 bytes. Windows PowerShell 5.1's Get-Content reads
# files as ANSI, which turned the title's em dash into "â€”" and made this check fail on a correct deploy.
$utf8 = [System.Text.UTF8Encoding]::new($false)
$localHome = [System.IO.File]::ReadAllText((Join-Path $src 'index.html'), $utf8).Replace("`r`n", "`n")
$title = [regex]::Match($localHome, '<title>(.*?)</title>').Groups[1].Value
try {
    Add-Type -AssemblyName System.Net.Http -ErrorAction SilentlyContinue
    $hcLive = [System.Net.Http.HttpClient]::new()
    try {
        $hcLive.Timeout = [TimeSpan]::FromSeconds(20)
        $hcLive.DefaultRequestHeaders.CacheControl = [System.Net.Http.Headers.CacheControlHeaderValue]::Parse('no-cache, no-store')
        $hcLive.DefaultRequestHeaders.UserAgent.ParseAdd($DeployUserAgent)
        $liveBytes = $hcLive.GetByteArrayAsync("$($SiteUrl.TrimEnd('/'))/?nocache=$([DateTime]::UtcNow.Ticks)").GetAwaiter().GetResult()
    } finally { $hcLive.Dispose() }
    $liveHome = $utf8.GetString($liveBytes).Replace("`r`n", "`n")
    if ($liveHome -ceq $localHome) { "Live check: $SiteUrl serves the same homepage as local src/index.html ('$title')." }
    else {
        "Live check: $SiteUrl responds but its homepage differs from local src/index.html."
        "  If index.html was uploaded above, the FTP account is probably rooted in a different folder from the domain's"
        "  cPanel Document Root (for example inside public_html). See 'FTP account' at the top of this script."
    }
}
catch { "Live check: couldn't load $SiteUrl ($($_.Exception.Message)). The upload finished; check the site in a browser." }
