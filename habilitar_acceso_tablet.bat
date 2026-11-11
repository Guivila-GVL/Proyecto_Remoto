@echo off
chcp 65001 >nul
echo ========================================================
echo  Habilitando Regla de Firewall y Acceso para Tablet/iPad
echo ========================================================
echo.
echo 1. Comprobando / Creando regla de firewall para puerto 8002...
netsh advfirewall firewall show rule name="RobotOrganizador_8002" >nul 2>&1
if %errorlevel% neq 0 (
    echo Creando regla de entrada en el Firewall para el puerto TCP 8002...
    powershell -Command "New-NetFirewallRule -DisplayName 'RobotOrganizador_8002' -Direction Inbound -LocalPort 8002 -Protocol TCP -Action Allow"
    echo Regla creada con exito.
) else (
    echo La regla de firewall ya existe.
)

echo.
echo 2. Direcciones de acceso para tu iPad / Tablet:
python "%~dp0probar_conectividad_tablet.py"
echo.
echo ========================================================
pause
