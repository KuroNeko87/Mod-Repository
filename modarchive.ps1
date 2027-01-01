# Legacy Mod Archive tools for Windows. Run modarchive.bat, or: .\modarchive.ps1 capture --only wayback
# First run: creates a private Python environment in .venv and installs the packages in tools\requirements.txt.
# Works in Windows PowerShell 5.1 and PowerShell 7. The collection folder is only ever read.
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$tools = Join-Path $root 'tools'
$py = Join-Path $root '.venv\Scripts\python.exe'
$settings = Join-Path $root 'local-settings.json'
$env:PYTHONUTF8 = '1'
$env:PYTHONUNBUFFERED = '1'

function Find-Python {
    foreach ($c in @(@('py', '-3'), @('python'), @('python3'))) {
        if (Get-Command $c[0] -ErrorAction SilentlyContinue) {
            $rest = @($c | Select-Object -Skip 1)
            try {
                & $c[0] @rest -c 'import sys; sys.exit(0 if sys.version_info >= (3, 9) else 1)' 2>$null
                if ($LASTEXITCODE -eq 0) { return , $c }
            } catch { }
        }
    }
    throw 'Python 3.9 or newer was not found. Install it from https://www.python.org/downloads/ and tick "Add python.exe to PATH", then start this again.'
}

function Initialize-Tools {
    if (-not (Test-Path $py)) {
        $c = Find-Python
        $rest = @($c | Select-Object -Skip 1)
        Write-Host 'First run: preparing the tools. This can take a few minutes with no messages.'
        & $c[0] @rest -m venv (Join-Path $root '.venv')
        if ($LASTEXITCODE -ne 0) { throw 'Could not create the Python environment.' }
        & $py -m pip install --quiet --disable-pip-version-check -r (Join-Path $tools 'requirements.txt')
        if ($LASTEXITCODE -ne 0) { Remove-Item -Recurse -Force (Join-Path $root '.venv'); throw 'Could not install the needed packages. Check the internet connection and start this again.' }
    }
}

function Invoke-Tool {
    Push-Location $tools
    try { & $py -u -m modarchive @args | Out-Host; return $LASTEXITCODE } finally { Pop-Location }
}

function Get-Collection {
    $path = $null
    if (Test-Path $settings) { $path = (Get-Content $settings -Raw -Encoding UTF8 | ConvertFrom-Json).collection }
    if (-not $path) { $path = 'F:\PrismLauncher\mods' }
    while (-not (Test-Path -LiteralPath $path -PathType Container)) { $path = (Read-Host "Folder with the mods (not found: $path)").Trim('"') }
    @{ collection = $path } | ConvertTo-Json | Set-Content $settings -Encoding UTF8
    return $path
}

function Send-Unknown {
    Write-Host 'This uploads files from the collection that VirusTotal has never seen. Its users can then see them.'
    if ((Read-Host 'Type Y to go on') -notmatch '^[yY]') { return }
    $folder = Get-Collection
    $s = Read-Host 'Paste your VirusTotal API key (it is not shown or saved)' -AsSecureString
    $env:VT_API_KEY = (New-Object System.Net.NetworkCredential('', $s)).Password
    try { [void](Invoke-Tool virustotal-send $folder) } finally { Remove-Item Env:VT_API_KEY -ErrorAction SilentlyContinue }
}

Initialize-Tools
if ($args.Count -gt 0) { exit (Invoke-Tool @args) }

while ($true) {
    Write-Host ''
    Write-Host 'Legacy Mod Archive'
    Write-Host '  1  Save web pages: original and Wayback copies (can be stopped and continued)'
    Write-Host '  2  Save web pages: Wayback copies only'
    Write-Host '  3  Check that the collection is unchanged'
    Write-Host '  4  Look for files the catalog does not know'
    Write-Host '  5  Check records, write reports and build the website'
    Write-Host '  6  Open the website preview'
    Write-Host '  7  Make or update a backup of the collection'
    Write-Host '  8  Write the hosting manifests (nothing is uploaded)'
    Write-Host '  9  Run the tool tests'
    Write-Host ' 10  Send files VirusTotal does not know yet (they become visible to its users)'
    Write-Host '  0  Exit'
    switch (Read-Host 'Number') {
        '1' { [void](Invoke-Tool capture); [void](Invoke-Tool capture-check) }
        '2' { [void](Invoke-Tool capture --only wayback); [void](Invoke-Tool capture-check) }
        '3' { [void](Invoke-Tool verify (Get-Collection)) }
        '4' { [void](Invoke-Tool new (Get-Collection)) }
        '5' { if ((Invoke-Tool validate) -eq 0) { [void](Invoke-Tool reports); [void](Invoke-Tool build) } }
        '6' { $p = Join-Path $root 'site\preview\index.html'; if (Test-Path $p) { Invoke-Item $p } else { Write-Host 'Choose 5 first.' } }
        '7' { $d = (Read-Host 'Backup folder, best on another drive').Trim('"'); if ($d) { [void](Invoke-Tool backup (Get-Collection) $d) } }
        '8' { [void](Invoke-Tool hosting) }
        '9' { Push-Location $tools; try { & $py -m unittest discover -s tests } finally { Pop-Location } }
        '10' { Send-Unknown }
        '0' { exit 0 }
        default { Write-Host 'Type one of the numbers above.' }
    }
}
