$src = Join-Path $PSScriptRoot "..\04_producto_software"
$dst = Join-Path $PSScriptRoot "3_Producto_Software_IHC_IO_G3.zip"
if (Test-Path $dst) { Remove-Item -Force $dst }
Compress-Archive -Path "$src\*" -DestinationPath $dst -CompressionLevel Optimal
Write-Host "[OK] Generado: $dst"
