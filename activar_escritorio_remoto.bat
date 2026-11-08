@echo off
:: Script para habilitar y reiniciar Escritorio Remoto (RDP) en Windows 10 Pro
chcp 65001 >nul
echo ========================================================
echo   ACTIVADOR DE ESCRITORIO REMOTO (WINDOWS 10 PRO)
echo ========================================================
echo.

:: Comprobar si somos Administrador
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo [INFO] Solicitando permisos de Administrador...
    powershell -Command "Start-Process cmd -ArgumentList '/c \"\"%~f0\"\"' -Verb RunAs"
    exit /b
)

echo [1/4] Habilitando Escritorio Remoto en el Registro...
reg add "HKLM\System\CurrentControlSet\Control\Terminal Server" /v fDenyTSConnections /t REG_DWORD /d 0 /f

echo [2/4] Desactivando requisito estricto de NLA para compatibilidad total con movil...
reg add "HKLM\System\CurrentControlSet\Control\Terminal Server\WinStations\RDP-Tcp" /v UserAuthentication /t REG_DWORD /d 0 /f

echo [3/4] Habilitando reglas del Firewall de Windows para Escritorio Remoto...
netsh advfirewall firewall set rule group="Escritorio remoto" new enable=Yes
netsh advfirewall firewall set rule group="remote desktop" new enable=Yes >nul 2>&1

echo [4/4] Reiniciando el servicio de Escritorio Remoto para abrir el puerto 3389...
sc config TermService start= auto
net stop TermService /y >nul 2>&1
net start TermService

echo.
echo ========================================================
echo   ¡TODO LISTO Y PUERTO 3389 ABIERTO!
echo ========================================================
echo.
echo Tus datos de conexion:
echo   - IP en Tailscale: 100.84.60.82
echo   - IP local Wi-Fi:  192.168.1.167
echo   - Usuario:         guill
echo.
echo Pulsa cualquier tecla para cerrar esta ventana...
pause >nul
