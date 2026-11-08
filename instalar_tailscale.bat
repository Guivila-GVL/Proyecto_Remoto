@echo off
:: Script para instalar Tailscale mediante winget
chcp 65001 >nul
echo ========================================================
echo   INSTALADOR DE TAILSCALE (RED SEGURA ZERO-TRUST)
echo ========================================================
echo.
echo Descargando e instalando Tailscale de forma desatendida...
winget install Tailscale.Tailscale --accept-source-agreements --accept-package-agreements
echo.
echo ========================================================
echo   Instalación finalizada.
echo   Por favor abre Tailscale desde el menú Inicio o la barra
echo   de tareas para iniciar sesión con tu cuenta de Google o Microsoft.
echo ========================================================
echo.
pause
