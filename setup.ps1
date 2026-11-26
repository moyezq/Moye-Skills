#Requires -Version 5.1
# 读取仓库根目录 .env，把各产品的个人 skills 目录联接到本仓 skills/。
# dsh 已安装时，另外把 templates/dsh-agents.md 写入它的 AGENTS.md（中文思考与回答）。

$ErrorActionPreference = "Stop"
$repoRoot = $PSScriptRoot
$skillsDir = Join-Path $repoRoot "skills"
$envFile = Join-Path $repoRoot ".env"
$dshTemplate = Join-Path $repoRoot "templates\dsh-agents.md"

if (-not (Test-Path $skillsDir)) {
    throw "missing skills directory: $skillsDir"
}
if (-not (Test-Path $envFile)) {
    Copy-Item (Join-Path $repoRoot ".env.example") $envFile
    throw "created .env from .env.example; fill the paths and rerun"
}

function Read-DotEnv([string]$path) {
    $map = @{}
    Get-Content $path -Encoding UTF8 | ForEach-Object {
        $line = $_.Trim()
        if ($line -eq "" -or $line.StartsWith("#")) { return }
        $eq = $line.IndexOf("=")
        if ($eq -lt 1) { return }
        $key = $line.Substring(0, $eq).Trim()
        $value = $line.Substring($eq + 1).Trim()
        $map[$key] = [Environment]::ExpandEnvironmentVariables($value)
    }
    return $map
}

function Set-SkillsJunction([string]$linkPath, [string]$target) {
    if ([string]::IsNullOrWhiteSpace($linkPath)) { return }
    $target = (Resolve-Path $target).Path
    if (Test-Path $linkPath) {
        $item = Get-Item $linkPath
        if ($item.LinkType -eq "Junction") {
            $current = [string]$item.Target
            if ($current.TrimEnd("\") -eq $target.TrimEnd("\")) {
                Write-Output "ok $linkPath -> $target"
                return
            }
            cmd /c rmdir $linkPath
        } else {
            $backup = "$linkPath.bak-$(Get-Date -Format yyyyMMdd)"
            if (Test-Path $backup) {
                throw "backup already exists: $backup"
            }
            Rename-Item $linkPath $backup
            Write-Output "backup $backup"
        }
    }
    $parent = Split-Path $linkPath -Parent
    if (-not (Test-Path $parent)) {
        New-Item -ItemType Directory -Path $parent | Out-Null
    }
    cmd /c mklink /J $linkPath $target
    if ($LASTEXITCODE -ne 0) {
        throw "mklink failed: $linkPath -> $target"
    }
    Write-Output "link $linkPath -> $target"
}

function Resolve-DshHome {
    if (-not [string]::IsNullOrWhiteSpace($env:DSH_HOME)) {
        return $env:DSH_HOME
    }
    return (Join-Path $env:USERPROFILE ".dsh")
}

# Writes the language-preference block into <dshHome>/AGENTS.md.
# Idempotent: the block is delimited by HTML comment markers, so a rerun that
# finds the begin marker does nothing. Existing content is kept; the block is
# appended after it. The block itself lives in templates/dsh-agents.md so this
# script stays free of non-ASCII literals (Windows PowerShell 5.1 reads a
# BOM-less script as ANSI and would corrupt them).
function Set-DshLanguagePreference([string]$dshHome) {
    if (-not (Test-Path $dshTemplate)) {
        throw "missing template: $dshTemplate"
    }
    $begin = "<!-- dsh-cn-language:begin -->"
    $block = [System.IO.File]::ReadAllText($dshTemplate, [System.Text.Encoding]::UTF8).TrimEnd()
    $path = Join-Path $dshHome "AGENTS.md"
    try {
        $existing = ""
        if (Test-Path $path) {
            $existing = [System.IO.File]::ReadAllText($path)
        }
        if ($existing.Contains($begin)) {
            Write-Output "ok $path (language preference)"
            return
        }
        if ([string]::IsNullOrWhiteSpace($existing)) {
            $text = $block + "`r`n"
        } else {
            $text = $existing.TrimEnd() + "`r`n`r`n" + $block + "`r`n"
        }
        $utf8NoBom = New-Object System.Text.UTF8Encoding($false)
        [System.IO.File]::WriteAllText($path, $text, $utf8NoBom)
        Write-Output "write $path (language preference)"
    } catch {
        Write-Output "skip $path (language preference: $($_.Exception.Message))"
    }
}

$cfg = Read-DotEnv $envFile
$dshHome = Resolve-DshHome
$dshInstalled = Test-Path $dshHome
Set-SkillsJunction $cfg["CURSOR_SKILLS"] $skillsDir
Set-SkillsJunction $cfg["DSH_SKILLS"] $skillsDir
Set-SkillsJunction $cfg["CODEX_SKILLS"] $skillsDir
if (-not [string]::IsNullOrWhiteSpace($cfg["DSH_SKILLS"]) -and $dshInstalled) {
    Set-DshLanguagePreference $dshHome
}
