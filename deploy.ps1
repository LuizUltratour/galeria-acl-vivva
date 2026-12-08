<#
  deploy.ps1 — Deploy da galeria VIVVA+ Paranaguá para o AWS S3.

  Uso:
    ./deploy.ps1             # sync completo + cache-control no HTML/JS
    ./deploy.ps1 -QuickHtml  # atualiza só index.html e inject.js
    ./deploy.ps1 -Originals  # inclui os originais de assets/imagens (~280 MB)

  Pré-requisitos: AWS CLI instalado e credenciais (aws configure, regiao sa-east-1).
#>
param([switch]$QuickHtml, [switch]$Originals)

$ErrorActionPreference = 'Stop'
$Bucket = 's3://skylineip/Tour Virtual/ACL Construtora/galeria-vivva'
$NoCache = 'no-cache,no-store,must-revalidate'
Set-Location -Path $PSScriptRoot

if (-not (Get-Command aws -ErrorAction SilentlyContinue)) {
  Write-Host 'ERRO: AWS CLI nao encontrado no PATH.' -ForegroundColor Red
  exit 1
}

function Copy-NoCache($file) {
  aws s3 cp $file "$Bucket/$file" --cache-control $NoCache
  if ($LASTEXITCODE -ne 0) { throw "Falha ao enviar $file" }
}

if (-not $QuickHtml) {
  $ex = @('--exclude', '.git/*', '--exclude', '.claude/*', '--exclude', '*.py', '--exclude', '*__pycache__/*', '--exclude', '*.ps1',
          '--exclude', '*.md', '--exclude', '.gitattributes', '--exclude', '.gitignore',
          '--exclude', 'index.src.html', '--exclude', '*.pdf', '--exclude', '*Thumbs.db')
  if (-not $Originals) { $ex += @('--exclude', 'assets/imagens/*') }
  aws s3 sync . "$Bucket/" @ex --delete
  if ($LASTEXITCODE -ne 0) { throw 'Falha no sync' }
}
Copy-NoCache 'index.html'
Copy-NoCache 'inject.js'

Write-Host 'Deploy concluido.' -ForegroundColor Green
Write-Host 'https://skylineip.s3.sa-east-1.amazonaws.com/Tour+Virtual/ACL+Construtora/galeria-vivva/index.html' -ForegroundColor DarkGray
