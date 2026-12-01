param([switch]$Browser, [switch]$Docker, [string]$PythonPath)
$ErrorActionPreference = 'Stop'
Push-Location (Join-Path $PSScriptRoot '..')
try {
    $python = $PythonPath
    if (!$python) { $python = Join-Path $PWD.Path '.venv/Scripts/python.exe' }
    if (!(Test-Path -LiteralPath $python)) { throw 'Set up the Python environment using the README first.' }
    & $python -m compileall -q backend tests
    if ($LASTEXITCODE) { throw 'Python syntax checks failed.' }
    & $python -m pytest -q
    if ($LASTEXITCODE) { throw 'Backend tests failed.' }
    npm.cmd --prefix frontend test
    if ($LASTEXITCODE) { throw 'Frontend tests failed.' }
    npm.cmd --prefix frontend run build
    if ($LASTEXITCODE) { throw 'TypeScript or production build failed.' }
    if ($Browser) {
        Invoke-RestMethod 'http://127.0.0.1:8000/health/ready' | Out-Null
        npm.cmd --prefix frontend run test:e2e
        if ($LASTEXITCODE) { throw 'Browser tests failed.' }
    }
    if ($Docker) {
        docker compose config --quiet
        if ($LASTEXITCODE) { throw 'Compose validation failed.' }
        docker compose build
        if ($LASTEXITCODE) { throw 'Compose build failed.' }
    }
} finally {
    Pop-Location
}
