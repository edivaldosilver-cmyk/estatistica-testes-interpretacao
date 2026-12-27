#Requires -Version 5.1
<#
.SYNOPSIS
    Instala a skill estatistica-testes-interpretacao no OpenCode.

.DESCRIPTION
    Copia o SKILL.md (situado na mesma pasta que este script) para
    %USERPROFILE%\.config\opencode\skills\estatistica-testes-interpretacao\
    Cria a pasta de destino se nao existir e faz backup do SKILL.md anterior,
    caso exista.

    Grava em UTF-8 sem BOM, compativel com o PowerShell 5.1.

.EXAMPLE
    .\install.ps1

.EXAMPLE
    .\install.ps1 -SkillPath "C:\caminho\SKILL.md" -Force
#>

[CmdletBinding()]
param(
    [string]$SkillPath,
    [switch]$Force,
    [switch]$WhatIfMode
)

$ErrorActionPreference = 'Stop'

$skillName = 'estatistica-testes-interpretacao'
$sourceDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$destDir   = Join-Path $env:USERPROFILE ".config\opencode\skills\$skillName"
$destFile  = Join-Path $destDir 'SKILL.md'

if (-not $SkillPath) {
    $SkillPath = Join-Path $sourceDir 'SKILL.md'
}

Write-Host "==> Skill: $skillName" -ForegroundColor Cyan

# ---------------------------------------------------------------- origem
if (-not (Test-Path -LiteralPath $SkillPath)) {
    Write-Error "SKILL.md nao encontrado em: $SkillPath"
    exit 1
}

$content = [System.IO.File]::ReadAllText($SkillPath, [System.Text.UTF8Encoding]::new($false))

if ($content -notmatch '^---\s*[\r\n]') {
    Write-Warning "O SKILL.md nao comeca por frontmatter ('---'). A instalar na mesma."
}

$bytes = [System.IO.File]::ReadAllBytes($SkillPath)
if ($bytes.Length -ge 3 -and $bytes[0] -eq 0xEF -and $bytes[1] -eq 0xBB -and $bytes[2] -eq 0xBF) {
    Write-Warning "O SKILL.md contem BOM. O conteudo sera gravado sem BOM."
}

Write-Host "    Origem : $SkillPath ($($bytes.Length) bytes)"

# ---------------------------------------------------------------- destino
if (-not (Test-Path -LiteralPath $destDir)) {
    if ($WhatIfMode) {
        Write-Host "    [WhatIf] Criaria: $destDir" -ForegroundColor Yellow
    }
    else {
        New-Item -ItemType Directory -Force -Path $destDir | Out-Null
        Write-Host "    Pasta criada: $destDir"
    }
}

$hadPrevious = Test-Path -LiteralPath $destFile
if ($hadPrevious) {
    if (-not $Force -and -not $WhatIfMode) {
        $reply = Read-Host "Ja existe um SKILL.md em destino. Substituir? (S/n)"
        if ($reply -and $reply -notmatch '^[SsYy]') {
            Write-Host "    Instalacao cancelada pelo utilizador." -ForegroundColor Yellow
            exit 0
        }
    }

    if (-not $WhatIfMode) {
        $stamp  = Get-Date -Format 'yyyyMMdd-HHmmss'
        $backup = "$destFile.bak-$stamp"
        Copy-Item -LiteralPath $destFile -Destination $backup -Force
        Write-Host "    Backup: $backup" -ForegroundColor DarkGray
    }
}

if ($WhatIfMode) {
    Write-Host "    [WhatIf] Gralaria $content.Length caracteres em: $destFile" -ForegroundColor Yellow
}
else {
    # UTF-8 sem BOM, sem quebra de linha final adicional
    [System.IO.File]::WriteAllText($destFile, $content, [System.Text.UTF8Encoding]::new($false))
    $written = (Get-Item -LiteralPath $destFile).Length
    Write-Host "    Destino: $destFile ($written bytes)" -ForegroundColor Green
}

# ---------------------------------------------------------------- verificacao
if (-not $WhatIfMode) {
    $check = [System.IO.File]::ReadAllText($destFile, [System.Text.UTF8Encoding]::new($false))
    $ok = $check -match '^---\s*[\r\n]' -and $check -match 'name:\s*estatistica-testes-interpretacao'

    if ($ok) {
        Write-Host "==> Instalada com sucesso." -ForegroundColor Green
        Write-Host "    Reinicia o OpenCode para a skill ficar disponivel." -ForegroundColor Cyan
        exit 0
    }
    else {
        Write-Error "Verificacao falhou: o SKILL.md em destino nao tem frontmatter valido."
        exit 1
    }
}
