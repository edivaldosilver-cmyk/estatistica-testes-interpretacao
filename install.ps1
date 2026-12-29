# install.ps1 — instala o skill stats-skills-pt em múltiplos agentes
# Uso: ./install.ps1 [agente ...] [-Project]
# Cria backup com timestamp, copia SKILL.md, references/ e examples/, grava em UTF-8 sem BOM e verifica os primeiros bytes.

param(
    [Parameter(Position = 0)]
    [string[]]$Target = @("opencode"),
    [switch]$Project,
    [switch]$Help
)

$ErrorActionPreference = "Stop"

$skillName = "stats-skills-pt"
$allAgents = @("opencode", "claude", "codex", "gemini", "cursor", "copilot", "agents")

function Show-Usage {
    @"
Uso: ./install.ps1 [agente ...] [-Project]

Instala o skill stats-skills-pt (SKILL.md + references/ + examples/) no
diretório global de cada agente. Sem argumentos instala apenas no OpenCode.

Agentes:
  opencode   ~/.config/opencode/skills/stats-skills-pt   (padrão)
  claude     ~/.claude/skills/stats-skills-pt
  codex      ~/.codex/skills/stats-skills-pt
  gemini     ~/.gemini/skills/stats-skills-pt
  cursor     ~/.cursor/skills/stats-skills-pt
  copilot    ~/.copilot/skills/stats-skills-pt
  agents     ~/.agents/skills/stats-skills-pt   (Codex, Cursor, Gemini CLI, Copilot e Antigravity)
  all        todos os agentes acima

Opções:
  -Project   instala no diretório atual (ex.: .claude\skills\stats-skills-pt)
  -Help      mostra esta ajuda
"@
}

if ($Help) {
    Show-Usage
    exit 0
}

$src         = Join-Path $PSScriptRoot "SKILL.md"
$srcRefs     = Join-Path $PSScriptRoot "references"
$srcExamples = Join-Path $PSScriptRoot "examples"

if (-not (Test-Path $src)) {
    Write-Error "SKILL.md não encontrado em $PSScriptRoot"
    exit 1
}

$resolved = New-Object System.Collections.Generic.List[string]
foreach ($t in $Target) {
    foreach ($item in ($t -split ",")) {
        $name = $item.Trim().ToLowerInvariant()
        if (-not $name) { continue }
        if ($name -eq "all") {
            foreach ($a in $allAgents) {
                if (-not $resolved.Contains($a)) { $resolved.Add($a) }
            }
        } elseif ($allAgents -contains $name) {
            if (-not $resolved.Contains($name)) { $resolved.Add($name) }
        } else {
            Write-Error "Alvo desconhecido: $item (use -Help para ver os agentes suportados)"
            exit 1
        }
    }
}
if ($resolved.Count -eq 0) { $resolved.Add("opencode") }

$root = if ($Project) { (Get-Location).Path } else { $HOME }

function Get-TargetRelativePath([string]$agent) {
    switch ($agent) {
        "opencode" { if ($Project) { ".opencode\skills" } else { ".config\opencode\skills" } }
        "claude"   { ".claude\skills" }
        "codex"    { ".codex\skills" }
        "gemini"   { ".gemini\skills" }
        "cursor"   { ".cursor\skills" }
        "copilot"  { ".copilot\skills" }
        "agents"   { ".agents\skills" }
        default    { throw "Agente inválido: $agent" }
    }
}

foreach ($agent in $resolved) {
    $rel    = Get-TargetRelativePath $agent
    $dir    = Join-Path (Join-Path $root $rel) $skillName
    $path   = Join-Path $dir "SKILL.md"
    $refDir = Join-Path $dir "references"
    $exDir  = Join-Path $dir "examples"

    New-Item -ItemType Directory -Force -Path $dir | Out-Null

    $stamp = Get-Date -Format "yyyyMMdd-HHmmss"

    if (Test-Path $path) {
        Copy-Item $path "$path.$stamp.bak" -Force
        Write-Output "Backup criado: $path.$stamp.bak"
    }

    $content = Get-Content -Raw -Encoding UTF8 $src
    [System.IO.File]::WriteAllText($path, $content, [System.Text.UTF8Encoding]::new($false))

    if (Test-Path $srcRefs) {
        if (Test-Path $refDir) {
            Copy-Item $refDir "$refDir.$stamp.bak" -Recurse -Force
            Remove-Item $refDir -Recurse -Force
        }
        Copy-Item $srcRefs $refDir -Recurse -Force
        $nRefs = (Get-ChildItem $refDir -Recurse -File).Count
        Write-Output "Referências instaladas: $nRefs ficheiros"
    }

    if (Test-Path $srcExamples) {
        if (Test-Path $exDir) {
            Copy-Item $exDir "$exDir.$stamp.bak" -Recurse -Force
            Remove-Item $exDir -Recurse -Force
        }
        Copy-Item $srcExamples $exDir -Recurse -Force
        $pycache = Join-Path $exDir "__pycache__"
        if (Test-Path $pycache) { Remove-Item $pycache -Recurse -Force }
        $nExamples = (Get-ChildItem $exDir -Recurse -File).Count
        Write-Output "Exemplos instalados: $nExamples ficheiros"
    }

    $b = [System.IO.File]::ReadAllBytes($path)
    $hasBom = ($b.Length -ge 3 -and $b[0] -eq 0xEF -and $b[1] -eq 0xBB -and $b[2] -eq 0xBF)

    if ($hasBom) {
        Write-Error "BOM detetado em $path"
        exit 1
    }

    Write-Output "[$agent] Instalado: $path ($($b.Length) bytes)"
}
