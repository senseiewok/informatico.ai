#!/usr/bin/env python3
"""Regression tests for lazy <audio> DOM mounting in article-audio.mjs and deploy User-Agent headers.

Prevents:
1. Mounting a sourceless <audio> element (<audio preload="none" hidden playsinline> with getAttribute("src") === null)
   during _buildDOM(), which caused headless crawlers (meta-webindexer/1.1, meta-externalagent/1.1) to resolve `null`
   relative to each folio URL (`/<pillar>/<id>/null`, 152 HTTP 404s in Nov 2026).
2. Sending empty User-Agent ("-") headers from System.Net.Http.HttpClient in deploy/deploy.ps1.
3. Trailing-newline (`$`) or leading-dash (`--help`) bypasses in PowerShell parameter validation.
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDIO_MJS = ROOT / "src" / "modules" / "article-audio.mjs"
DEPLOY_PS1 = ROOT / "deploy" / "deploy.ps1"


def _find_node_cmd() -> tuple[list[str], dict[str, str]] | None:
    node_bin = shutil.which("node")
    if node_bin:
        return [node_bin], dict(os.environ)
    local_app = os.environ.get("LOCALAPPDATA", "")
    if local_app:
        vscode_exe = Path(local_app) / "Programs" / "Microsoft VS Code" / "Code.exe"
        if vscode_exe.is_file():
            env = dict(os.environ)
            env["ELECTRON_RUN_AS_NODE"] = "1"
            return [str(vscode_exe)], env
    return None


class AudioNullAndDeployTelemetryTests(unittest.TestCase):
    def setUp(self) -> None:
        self.audio_src = AUDIO_MJS.read_text(encoding="utf-8")
        self.deploy_src = DEPLOY_PS1.read_text(encoding="utf-8")

    def test_build_dom_does_not_mount_sourceless_audio_element(self) -> None:
        build_start = self.audio_src.index("_buildDOM() {")
        sync_start = self.audio_src.index("\n  _syncLabels(", build_start)
        build_body = self.audio_src[build_start:sync_start]
        self.assertNotIn('createElement("audio")', build_body)
        self.assertIn("this._audioEl = null;", build_body)
        self.assertIn("_ensureAudioElement(rawSrc)", self.audio_src)

    def test_ensure_audio_element_self_sanitizes_and_reuses_in_place(self) -> None:
        found = _find_node_cmd()
        if found is None:
            self.skipTest("No Node/Electron runtime available for ES module execution check")
        cmd_prefix, env = found
        mod_uri = AUDIO_MJS.resolve().as_uri()
        harness = f"""
class FakeNode {{
  constructor(tag) {{
    this.tagName = String(tag || '').toUpperCase();
    this.children = [];
    this.attrs = new Map();
    this.classList = {{ add() {{}} }};
    this.playbackRate = 1;
    this.readyState = 1;
    this.duration = 60;
    this.currentTime = 0;
  }}
  get firstChild() {{ return this.children[0] || null; }}
  appendChild(child) {{
    if (child.tagName === 'AUDIO' && !child.getAttribute('src')) {{
      throw new Error('Appended sourceless <audio> element into DOM');
    }}
    this.children.push(child);
    return child;
  }}
  removeChild(child) {{
    const idx = this.children.indexOf(child);
    if (idx >= 0) this.children.splice(idx, 1);
  }}
  setAttribute(k, v) {{ this.attrs.set(k, String(v)); }}
  getAttribute(k) {{ return this.attrs.has(k) ? this.attrs.get(k) : null; }}
  closest() {{ return null; }}
  querySelector() {{ return null; }}
  querySelectorAll() {{ return []; }}
  addEventListener() {{}}
  play() {{ return Promise.resolve(); }}
  pause() {{}}
}}
globalThis.HTMLElement = FakeNode;
globalThis.document = {{
  documentElement: {{ lang: 'en', dataset: {{}}, getAttribute: () => 'en' }},
  createElement: (tag) => new FakeNode(tag),
  querySelector: () => null,
  querySelectorAll: () => [],
}};
globalThis.window = {{
  location: {{ pathname: '/math/m02/' }},
  addEventListener() {{}},
  removeEventListener() {{}},
}};
const {{ TpArticleAudioElement }} = await import({json.dumps(mod_uri)});
const widget = new TpArticleAudioElement();
widget.setAttribute('data-folio', 'M.02');
widget.setAttribute('data-audio-src', '../../audio/m02-en.mp3');
widget.connectedCallback();
if (widget.children.filter((c) => c.tagName === 'AUDIO').length !== 0) {{
  throw new Error('Expected 0 <audio> elements on initial mount');
}}
// Direct sink calls with whitespace, null, or unsafe scheme must be rejected at _ensureAudioElement
for (const bad of [null, '', '   ', 'javascript:alert(1)', 'https://evil.example/a.mp3']) {{
  if (widget._ensureAudioElement(bad) !== null) {{
    throw new Error('_ensureAudioElement accepted unsafe input: ' + bad);
  }}
}}
if (widget.children.filter((c) => c.tagName === 'AUDIO').length !== 0) {{
  throw new Error('Mounted <audio> after rejected direct sink calls');
}}
if (widget._playMediaElementTrack('../../audio/m02-en.mp3', 0, 'en', 2) !== true) {{
  throw new Error('Failed valid media element track playback');
}}
let mounted = widget.children.filter((c) => c.tagName === 'AUDIO');
if (mounted.length !== 1 || mounted[0].getAttribute('src') !== '../../audio/m02-en.mp3') {{
  throw new Error('Expected 1 <audio> with valid src after first play');
}}
// Second track must reuse the existing <audio> element in place rather than appending a second node
if (widget._playMediaElementTrack('../../audio/m02-es.mp3', 0, 'es', 3) !== true) {{
  throw new Error('Failed second media element track playback');
}}
mounted = widget.children.filter((c) => c.tagName === 'AUDIO');
if (mounted.length !== 1 || mounted[0].getAttribute('src') !== '../../audio/m02-es.mp3') {{
  throw new Error('Expected in-place <audio> reuse with updated es-MX src');
}}
"""
        res = subprocess.run(
            [*cmd_prefix, "--input-type=module", "-e", harness],
            capture_output=True,
            text=True,
            encoding="utf-8",
            env=env,
            timeout=20,
        )
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)

    def test_deploy_script_sets_explicit_user_agent_on_every_http_client(self) -> None:
        self.assertIn("$DeployUserAgent = 'SenseiEwokCFLab/0.1", self.deploy_src)
        self.assertNotIn("New-Object System.Net.Http.HttpClient", self.deploy_src)
        self.assertNotIn("Invoke-WebRequest", self.deploy_src)
        created = Counter(
            re.findall(r"\$(\w+)\s*=\s*\[System\.Net\.Http\.HttpClient\]::new\(\)", self.deploy_src)
        )
        tagged = Counter(
            re.findall(
                r"\$(\w+)\.DefaultRequestHeaders\.UserAgent\.ParseAdd\(\$DeployUserAgent\)",
                self.deploy_src,
            )
        )
        self.assertGreaterEqual(sum(created.values()), 3)
        self.assertEqual(created, tagged, f"HttpClient creation vs User-Agent mismatch: {created} vs {tagged}")

    def test_deploy_powershell_ast_and_strict_anchor_validation(self) -> None:
        self.assertIn(r"\A[A-Za-z0-9](?:[A-Za-z0-9.\-]*[A-Za-z0-9])?\z", self.deploy_src)
        self.assertIn(r"\A[A-Za-z0-9._][A-Za-z0-9._/\-]*\z", self.deploy_src)
        pwsh_bin = shutil.which("pwsh")
        if not pwsh_bin:
            self.skipTest("pwsh not installed on PATH")
        env = dict(os.environ)
        env["DEPLOY_PS1_PATH"] = str(DEPLOY_PS1)
        ps_check = r"""
$tokens = $null; $errors = $null
$ast = [System.Management.Automation.Language.Parser]::ParseFile($env:DEPLOY_PS1_PATH, [ref]$tokens, [ref]$errors)
if ($errors.Count -gt 0) { $errors | ForEach-Object { Write-Error $_.ToString() }; exit 1 }
$hostRx = '\A[A-Za-z0-9](?:[A-Za-z0-9.\-]*[A-Za-z0-9])?\z'
$dirRx  = '\A[A-Za-z0-9._][A-Za-z0-9._/\-]*\z'
foreach ($badHost in @("example.com`n", "--help", "-bad.host", "bad.host-")) {
    if ($badHost -match $hostRx) { throw "Accepted hostile host: $badHost" }
}
foreach ($goodHost in @("ftp.example.net", "a", "sub-1.host2.org")) {
    if ($goodHost -notmatch $hostRx) { throw "Rejected valid host: $goodHost" }
}
foreach ($badDir in @("informatico.ai`n", "-flag", "--option")) {
    if ($badDir -match $dirRx) { throw "Accepted hostile dir: $badDir" }
}

# Guard against PowerShell case-insensitive variable collisions (e.g. $curl vs $cUrl overwriting curl.exe path).
function Get-CaseInsensitiveVarCollisions($targetAst) {
    $vars = $targetAst.FindAll({ param($n) $n -is [System.Management.Automation.Language.VariableExpressionAst] }, $true)
    $byLower = @{}
    foreach ($v in $vars) {
        $name = $v.VariablePath.UserPath -replace '^(?:script|global|local|private):', ''
        $low = $name.ToLowerInvariant()
        if (-not $byLower.ContainsKey($low)) {
            $byLower[$low] = [System.Collections.Generic.HashSet[string]]::new([System.StringComparer]::Ordinal)
        }
        [void]$byLower[$low].Add($name)
    }
    $found = @()
    foreach ($kv in $byLower.GetEnumerator()) {
        if ($kv.Value.Count -gt 1) {
            $found += ($kv.Value -join ' vs ')
        }
    }
    return $found
}
$collisions = @(Get-CaseInsensitiveVarCollisions $ast)
if ($collisions.Count -gt 0) {
    throw "Case-insensitive PowerShell variable collision(s) in deploy.ps1: $($collisions -join '; ')"
}
$curlAssigns = @(
    $ast.FindAll({ param($n) $n -is [System.Management.Automation.Language.AssignmentStatementAst] }, $true) |
    Where-Object { $_.Left -is [System.Management.Automation.Language.VariableExpressionAst] -and ($_.Left.VariablePath.UserPath -replace '^(?:script|global|local|private):', '') -ieq 'curlExe' }
)
if ($curlAssigns.Count -ne 1) {
    throw "Expected exactly 1 assignment to `$curlExe in deploy.ps1, found $($curlAssigns.Count)"
}

# Positive control (planted defect): verify Get-CaseInsensitiveVarCollisions catches $curl vs $cUrl directly.
$badAst = [System.Management.Automation.Language.Parser]::ParseInput('$curl = "curl.exe"; $cUrl = "https://informatico.ai/"', [ref]$null, [ref]$null)
$badCollisions = @(Get-CaseInsensitiveVarCollisions $badAst)
if ($badCollisions.Count -ne 1 -or $badCollisions[0] -notmatch 'curl') {
    throw "Planted-defect canary failed to detect `$curl vs `$cUrl: $($badCollisions -join '; ')"
}
"""
        res = subprocess.run(
            [pwsh_bin, "-NoProfile", "-Command", ps_check],
            capture_output=True,
            text=True,
            encoding="utf-8",
            env=env,
            timeout=15,
        )
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)

    def test_deploy_manifest_normalization_dryrun_and_atomic_persistence(self) -> None:
        self.assertIn("deploy-manifest.local.json", self.deploy_src)
        self.assertIn("Save-DeployManifestAtomic", self.deploy_src)
        self.assertIn("[switch] $IgnoreManifest", self.deploy_src)
        self.assertIn("?nocache=$canaryBust", self.deploy_src)
        self.assertIn("?nocache=$probeBust", self.deploy_src)
        self.assertIn(r"-cmatch '\A[0-9a-f]{64}\z'", self.deploy_src)
        self.assertIn("$canariesOk = ($canaryCandidates.Count -gt 0)", self.deploy_src)
        # Verify Add-Type System.Net.Http precedes first HttpClient::new() for Windows PowerShell 5.1 compatibility.
        self.assertLess(
            self.deploy_src.index("Add-Type -AssemblyName System.Net.Http"),
            self.deploy_src.index("[System.Net.Http.HttpClient]::new()"),
        )
        pwsh_bin = shutil.which("pwsh")
        if not pwsh_bin:
            self.skipTest("pwsh not installed on PATH")
        env = dict(os.environ)
        env["DEPLOY_PS1_PATH"] = str(DEPLOY_PS1)
        ps_manifest_test = r"""
$ErrorActionPreference = 'Stop'
$tokens = $null; $errors = $null
$ast = [System.Management.Automation.Language.Parser]::ParseFile($env:DEPLOY_PS1_PATH, [ref]$tokens, [ref]$errors)
if ($errors.Count -gt 0) { throw "Parse errors in deploy.ps1" }

# Extract real function definitions directly from deploy/deploy.ps1 AST so edits to deploy.ps1 are exercised directly.
$fnDefs = @{}
foreach ($fn in $ast.FindAll({ param($n) $n -is [System.Management.Automation.Language.FunctionDefinitionAst] }, $true)) {
    $fnDefs[$fn.Name] = $fn.Extent.Text
}
foreach ($reqFn in @('Get-NormalizedBytesSha256', 'Save-DeployManifestAtomic', 'Read-DeployManifestEntries', 'Select-UnverifiedCandidateFiles', 'Get-DeploySortRank')) {
    if (-not $fnDefs.ContainsKey($reqFn)) { throw "Missing function $reqFn in deploy.ps1" }
    Invoke-Expression $fnDefs[$reqFn]
}

$sha256Engine = [System.Security.Cryptography.SHA256]::Create()
$crlf = [System.Text.Encoding]::UTF8.GetBytes("<h1>Hola</h1>`r`n<p>Mundo</p>`r`n")
$lf   = [System.Text.Encoding]::UTF8.GetBytes("<h1>Hola</h1>`n<p>Mundo</p>`n")
$hTextCrlf = Get-NormalizedBytesSha256 $crlf $true
$hTextLf   = Get-NormalizedBytesSha256 $lf   $true
if ($hTextCrlf -cne $hTextLf) { throw "CRLF vs LF text hashes diverged: $hTextCrlf vs $hTextLf" }
if ($hTextLf -cnotmatch '\A[0-9a-f]{64}\z') { throw "Invalid SHA-256 hex digest: $hTextLf" }
$hBinCrlf  = Get-NormalizedBytesSha256 $crlf $false
if ($hBinCrlf -ceq $hTextLf) { throw "Binary mode unexpectedly normalized CRLF bytes" }

# Verify real Get-DeploySortRank places modules/ ahead of root index.html so contents-index.mjs & folio-router.mjs deploy before HTML skeletons.
$sampleRels = @('index.html', 'modules/folio-router.mjs', 'modules/contents-index.mjs', 'informatico.css', 'engineering/e06/index.html')
$sortedRels = @($sampleRels | Sort-Object @{ Expression = { Get-DeploySortRank $_ } }, @{ Expression = { $_ } })
if ($sortedRels[0] -cne 'informatico.css' -or $sortedRels[1] -cne 'modules/contents-index.mjs' -or $sortedRels[2] -cne 'modules/folio-router.mjs' -or $sortedRels[3] -cne 'index.html') {
    throw "Unexpected deploy upload order: $($sortedRels -join ', ')"
}

$tmpDir = Join-Path ([System.IO.Path]::GetTempPath()) ("informatico-manifest-test-" + [Guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Force -Path $tmpDir | Out-Null
try {
    $manifestFile = Join-Path $tmpDir 'deploy-manifest.local.json'
    $SiteUrl = 'https://informatico.ai/'
    $Server = 'ftp.example.net'
    $Port = 21
    $User = 'deployuser'
    $RemoteDir = ''
    $DryRun = $true
    Save-DeployManifestAtomic @{ 'index.html' = @{ sha256 = $hTextLf; updatedUtc = '2026-12-31T23:59:59.0000000Z' } }
    if (Test-Path -LiteralPath $manifestFile) { throw "DryRun must never write deploy-manifest.local.json" }

    $DryRun = $false
    Save-DeployManifestAtomic @{
        'index.html' = @{ sha256 = $hTextLf; updatedUtc = '2026-12-31T23:59:59.0000000Z' }
        'modules/contents-index.mjs' = @{ sha256 = $hBinCrlf.ToUpperInvariant(); updatedUtc = '2027-01-02T03:00:00.0000000Z' }
        '../outside.txt' = @{ sha256 = $hTextLf; updatedUtc = '2027-01-02T04:00:00.0000000Z' }
    }
    if (-not (Test-Path -LiteralPath $manifestFile)) { throw "Atomic write failed to create deploy-manifest.local.json" }
    $leftovers = @(Get-ChildItem -LiteralPath $tmpDir -Filter '*.tmp.*')
    if ($leftovers.Count -gt 0) { throw "Left stray temp file(s): $($leftovers.Name -join ', ')" }

    # Round-trip real Read-DeployManifestEntries across year boundary (verifies DateTime -> ISO-8601 UTC normalization, path allowlist, & descending sort).
    $loadedManifest = Get-Content -Raw -LiteralPath $manifestFile | ConvertFrom-Json
    $knownLocal = @{
        'index.html' = $hTextLf
        'modules/contents-index.mjs' = $hBinCrlf
        'engineering/e01/index.html' = ('a' * 64)
    }
    $reloaded = Read-DeployManifestEntries $loadedManifest $knownLocal
    if ($reloaded.ContainsKey('../outside.txt')) { throw "Accepted manifest entry outside local src allowlist" }
    $mostRecent = @($reloaded.GetEnumerator() | Sort-Object { $_.Value.updatedUtc } -Descending | Select-Object -First 1)
    if ($mostRecent[0].Key -cne 'modules/contents-index.mjs') {
        throw "Year-boundary ISO-8601 sort failed: picked $($mostRecent[0].Key) with $($mostRecent[0].Value.updatedUtc)"
    }
    if ($reloaded['index.html'].updatedUtc -notmatch '\A2026-12-31T23:59:59') {
        throw "Corrupted ISO-8601 updatedUtc after ConvertFrom-Json: $($reloaded['index.html'].updatedUtc)"
    }

    # Verify real Select-UnverifiedCandidateFiles never drops locally modified files that have stale hashes in verifiedLiveMap.
    $srcSim = Join-Path $tmpDir 'src'
    New-Item -ItemType Directory -Force -Path (Join-Path $srcSim 'engineering\e01') | Out-Null
    $fHome = Join-Path $srcSim 'index.html'
    $fE01  = Join-Path $srcSim 'engineering\e01\index.html'
    [System.IO.File]::WriteAllText($fHome, 'home')
    [System.IO.File]::WriteAllText($fE01, 'edited-e01')
    $verifiedSim = @{
        'index.html' = @{ sha256 = $hTextLf; updatedUtc = '2026-12-31T23:59:59.0000000Z' }
        'engineering/e01/index.html' = @{ sha256 = ('b' * 64); updatedUtc = '2026-12-31T23:59:59.0000000Z' }
    }
    $localHashesSim = @{
        'index.html' = $hTextLf
        'engineering/e01/index.html' = ('a' * 64)
    }
    $candObjs = @((Get-Item -LiteralPath $fHome), (Get-Item -LiteralPath $fE01))
    $remaining = Select-UnverifiedCandidateFiles $candObjs $srcSim $verifiedSim $localHashesSim
    if ($remaining.Count -ne 1 -or $remaining[0].FullName -cne $fE01) {
        throw "Select-UnverifiedCandidateFiles dropped locally modified file with stale manifest hash"
    }
} finally {
    Remove-Item -LiteralPath $tmpDir -Recurse -Force -ErrorAction SilentlyContinue
}
"""
        res = subprocess.run(
            [pwsh_bin, "-NoProfile", "-Command", ps_manifest_test],
            capture_output=True,
            text=True,
            encoding="utf-8",
            env=env,
            timeout=15,
        )
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)


if __name__ == "__main__":
    unittest.main()
