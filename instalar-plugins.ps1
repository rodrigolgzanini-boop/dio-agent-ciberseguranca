# No PowerShell, execute este arquivo se quiser os mentores em outros projetos.
# O catálogo é local. Mantenha a pasta do repositório no mesmo lugar.
$ErrorActionPreference = 'Stop'
Get-Command codex -ErrorAction Stop | Out-Null
$catalogo = Join-Path $PSScriptRoot '.agents/plugins/marketplace.json'
if (-not (Test-Path -LiteralPath $catalogo)) { throw 'Catalogo ausente. Baixe o repositorio completo.' }
codex plugin marketplace add $PSScriptRoot
if ($LASTEXITCODE -ne 0) { throw 'Nao foi possivel registrar o catalogo local.' }
foreach ($nome in @('appsec-dio', 'soc-dio', 'carreira-cyber')) {
    codex plugin add "$nome@mentores-dio"
    if ($LASTEXITCODE -ne 0) { throw "Falha ao instalar $nome." }
}
Write-Output 'Abra uma nova sessao do Codex para usar os mentores.'
