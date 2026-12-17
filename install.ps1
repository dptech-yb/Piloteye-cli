param(
    [string]$Version = $env:DATACORE_VERSION,
    [switch]$NoSetup,
    [switch]$AllowFileCredential,
    [switch]$Uninstall
)

$ErrorActionPreference = "Stop"
$Repo = "dptech-yb/Piloteye-cli"
$InstallRoot = if ($env:DATACORE_INSTALL_ROOT) { $env:DATACORE_INSTALL_ROOT } else { Join-Path $env:LOCALAPPDATA "DataCore\CLI" }
$VenvRoot = Join-Path $InstallRoot "venv"
$ScriptsDir = Join-Path $VenvRoot "Scripts"
$DataCoreExe = Join-Path $ScriptsDir "datacore.exe"
$InstallMarker = Join-Path $InstallRoot ".datacore-cli-install"
$Uninstaller = Join-Path $InstallRoot "uninstall.ps1"
$env:PYTHONUTF8 = "1"

if ($Uninstall) {
    $CurrentScript = $MyInvocation.MyCommand.Path
    if ((Test-Path -LiteralPath $Uninstaller) -and (-not $CurrentScript -or (Resolve-Path -LiteralPath $CurrentScript).Path -ne (Resolve-Path -LiteralPath $Uninstaller).Path)) {
        & $Uninstaller
        exit $LASTEXITCODE
    }
    if (-not (Test-Path -LiteralPath $InstallRoot)) {
        Write-Host "Piloteye Data CLI is not installed."
        exit 0
    }
    $TrimChars = [char[]]"\/"
    $ResolvedRoot = (Resolve-Path -LiteralPath $InstallRoot).Path.TrimEnd($TrimChars)
    $ResolvedHome = [System.IO.Path]::GetFullPath($HOME).TrimEnd($TrimChars)
    $VolumeRoot = [System.IO.Path]::GetPathRoot($ResolvedRoot).TrimEnd($TrimChars)
    if ($ResolvedRoot -eq $ResolvedHome -or $ResolvedRoot -eq $VolumeRoot) {
        throw "Refusing uninstall from unsafe path: $ResolvedRoot"
    }
    if (-not (Test-Path -LiteralPath $InstallMarker) -and -not (Test-Path -LiteralPath $DataCoreExe)) {
        throw "Refusing uninstall: $ResolvedRoot is not a Piloteye Data CLI installation."
    }
    if (Test-Path $DataCoreExe) {
        try { & $DataCoreExe auth logout | Out-Null } catch { }
        try { & $DataCoreExe skills uninstall --yes | Out-Null }
        catch { Write-Warning "Piloteye Data Skills could not be removed automatically." }
    }
    Remove-Item -Recurse -Force $InstallRoot -ErrorAction SilentlyContinue
    $parts = ([Environment]::GetEnvironmentVariable("Path", "User") -split ";") | Where-Object { $_ -and $_ -ne $ScriptsDir }
    [Environment]::SetEnvironmentVariable("Path", ($parts -join ";"), "User")
    Write-Host "Piloteye Data CLI and Piloteye Data Skills were removed."
    exit 0
}

$PythonExe = $null
$PythonPrefix = @()
if (Get-Command python -ErrorAction SilentlyContinue) {
    $PythonExe = "python"
} elseif (Get-Command py -ErrorAction SilentlyContinue) {
    $PythonExe = "py"
    $PythonPrefix = @("-3")
}
if (-not $PythonExe) {
    throw "Python 3.10 or newer is required: https://www.python.org/downloads/windows/"
}
& $PythonExe @PythonPrefix -c "import sys; raise SystemExit(0 if sys.version_info >= (3, 10) else 1)"
if ($LASTEXITCODE -ne 0) { throw "Python 3.10 or newer is required." }

if (-not $Version -or $Version -eq "latest") {
    $release = Invoke-RestMethod -Uri "https://api.github.com/repos/$Repo/releases/latest"
    $Version = $release.tag_name
}
if (-not $Version.StartsWith("v")) { $Version = "v$Version" }
$PackageVersion = $Version.Substring(1)
$Wheel = "piloteye_data-$PackageVersion-py3-none-any.whl"
$LegacyWheel = "datacore_cli-$PackageVersion-py3-none-any.whl"
$UninstallerName = "uninstall.ps1"
$Base = if ($env:DATACORE_RELEASE_BASE) { $env:DATACORE_RELEASE_BASE } else { "https://github.com/$Repo/releases/download/$Version" }
$TempRoot = Join-Path ([System.IO.Path]::GetTempPath()) ("datacore-cli-" + [guid]::NewGuid().ToString("N"))
New-Item -ItemType Directory -Path $TempRoot | Out-Null

try {
    Write-Host "Downloading Piloteye Data CLI $Version..."
    Invoke-WebRequest -Uri "$Base/SHA256SUMS" -OutFile (Join-Path $TempRoot "SHA256SUMS")
    Invoke-WebRequest -Uri "$Base/$UninstallerName" -OutFile (Join-Path $TempRoot $UninstallerName)
    $Primary = Get-Content (Join-Path $TempRoot "SHA256SUMS") | Where-Object { $_ -match "\s\*?$([regex]::Escape($Wheel))$" }
    $Legacy = Get-ChildItem -Path (Join-Path $VenvRoot "Lib\site-packages\datacore_cli-*.dist-info") -ErrorAction SilentlyContinue
    if (-not $Primary -or $Legacy) { $Wheel = $LegacyWheel }
    $checksumLine = Get-Content (Join-Path $TempRoot "SHA256SUMS") | Where-Object { $_ -match "\s\*?$([regex]::Escape($Wheel))$" } | Select-Object -First 1
    if (-not $checksumLine) { throw "Release checksum entry is missing." }
    Invoke-WebRequest -Uri "$Base/$Wheel" -OutFile (Join-Path $TempRoot $Wheel)
    $Expected = ($checksumLine -split "\s+")[0].ToLowerInvariant()
    $Actual = (Get-FileHash -Algorithm SHA256 (Join-Path $TempRoot $Wheel)).Hash.ToLowerInvariant()
    if ($Actual -ne $Expected) { throw "SHA256 verification failed; refusing installation." }

    $uninstallerChecksumLine = Get-Content (Join-Path $TempRoot "SHA256SUMS") | Where-Object { $_ -match "\s\*?$([regex]::Escape($UninstallerName))$" } | Select-Object -First 1
    if (-not $uninstallerChecksumLine) { throw "Uninstaller checksum entry is missing." }
    $UninstallerExpected = ($uninstallerChecksumLine -split "\s+")[0].ToLowerInvariant()
    $UninstallerActual = (Get-FileHash -Algorithm SHA256 (Join-Path $TempRoot $UninstallerName)).Hash.ToLowerInvariant()
    if ($UninstallerActual -ne $UninstallerExpected) { throw "Uninstaller SHA256 verification failed; refusing installation." }

    New-Item -ItemType Directory -Force -Path $InstallRoot | Out-Null
    if (-not (Test-Path (Join-Path $ScriptsDir "python.exe"))) {
        & $PythonExe @PythonPrefix -m venv $VenvRoot
    }
    & (Join-Path $ScriptsDir "python.exe") -m pip install --disable-pip-version-check --upgrade (Join-Path $TempRoot $Wheel)
    if ($LASTEXITCODE -ne 0) { throw "pip installation failed." }
    Set-Content -LiteralPath $InstallMarker -Value $PackageVersion -NoNewline
    Copy-Item -Force (Join-Path $TempRoot $UninstallerName) $Uninstaller

    $UserPath = [Environment]::GetEnvironmentVariable("Path", "User")
    $PathParts = @($UserPath -split ";" | Where-Object { $_ })
    if ($PathParts -notcontains $ScriptsDir) {
        $PathParts += $ScriptsDir
        [Environment]::SetEnvironmentVariable("Path", ($PathParts -join ";"), "User")
        Write-Host "Added $ScriptsDir to the user PATH."
    }
    foreach ($Name in @("pd", "pe", "piloteye", "piloteye-data", "dc", "datacore")) {
        $Existing = Get-Command $Name -ErrorAction SilentlyContinue
        if ($Existing -and $Existing.Source -ne (Join-Path $ScriptsDir "$Name.exe")) {
            Write-Warning "Kept existing command $Name. Use $ScriptsDir\$Name.exe instead."
        }
    }
    if (($env:Path -split ";") -notcontains $ScriptsDir) { $env:Path += ";$ScriptsDir" }

    Write-Host "Installed Piloteye Data CLI $PackageVersion."
    if (-not $NoSetup) {
        if ($AllowFileCredential) { & $DataCoreExe setup --allow-file-credential }
        else { & $DataCoreExe setup }
    } else {
        & $DataCoreExe skills install --force
        $SetupCli = Join-Path $ScriptsDir 'piloteye-data.exe'
        if (-not (Test-Path -LiteralPath $SetupCli)) { $SetupCli = $DataCoreExe }
        Write-Host "To authorize this device, run & '$SetupCli' setup"
    }
}
finally {
    Remove-Item -Recurse -Force $TempRoot -ErrorAction SilentlyContinue
}
