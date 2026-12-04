# Simula un incidente: ráfaga de peticiones con payloads XSS contra la app monitoreada.
# Uso (PowerShell):  .\simular_incidente.ps1
$base = "http://localhost:5001/"
$payloads = @(
  "<script>alert(1)</script>",
  "<img src=x onerror=alert(1)>",
  "<svg onload=alert(1)>",
  "javascript:alert(1)"
)
Write-Host "Tráfico normal..."
1..10 | ForEach-Object { Invoke-WebRequest -UseBasicParsing "$($base)?input=hola" | Out-Null; Start-Sleep -Milliseconds 300 }
Write-Host "Ráfaga de ataque XSS (40 peticiones)..."
1..40 | ForEach-Object {
  $p = [uri]::EscapeDataString($payloads[$_ % $payloads.Count])
  Invoke-WebRequest -UseBasicParsing "$($base)?input=$p" | Out-Null
  Start-Sleep -Milliseconds 250
}
Write-Host "Peticiones a rutas inexistentes (404, típico de escáneres)..."
"robots.txt","admin","login","sitemap.xml","backup.zip" | ForEach-Object {
  try { Invoke-WebRequest -UseBasicParsing "$($base)$_" | Out-Null } catch {}
}
Write-Host "Listo. Revisa el dashboard en Grafana."
