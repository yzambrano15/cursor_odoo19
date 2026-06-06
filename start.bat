@echo off
echo Iniciando contenedores Docker de Odoo 19...
docker compose up -d
echo.
echo Odoo 19 esta iniciandose. Puedes acceder en tu navegador en:
echo http://localhost:8069
echo (Espera unos segundos a que cargue la base de datos la primera vez)
echo.
echo Mostrando logs de Odoo en tiempo real. Presiona Ctrl+C para salir de los logs (los contenedores seguiran activos)...
docker compose logs -f web
