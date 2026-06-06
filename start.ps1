Write-Host "Iniciando contenedores Docker de Odoo 19..." -ForegroundColor Cyan
docker compose up -d

Write-Host "`nOdoo 19 está iniciándose. Puedes acceder en tu navegador en:" -ForegroundColor Green
Write-Host "http://localhost:8069" -ForegroundColor Yellow
Write-Host " (Espera unos segundos a que cargue la base de datos la primera vez)`n"

Write-Host "Mostrando logs de Odoo en tiempo real. Presiona Ctrl+C para salir de los logs (los contenedores seguirán activos en segundo plano):" -ForegroundColor DarkGray
docker compose logs -f web
