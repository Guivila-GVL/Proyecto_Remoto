@echo off
title Servicios Remotos - PC Principal (desktop-jepf068)
echo ========================================================
echo   ABRIENDO SERVICIOS DEL PC PRINCIPAL VIA TAILSCALE
echo   Host: desktop-jepf068 (100.84.60.82)
echo ========================================================
echo.
echo [1/6] Robot Organizador (Puerto 8002)
start "" "http://100.84.60.82:8002"

echo [2/6] n8n Automation (Puerto 5678)
start "" "http://100.84.60.82:5678"

echo [3/6] Grafana Dashboards (Puerto 3000)
start "" "http://100.84.60.82:3000"

echo [4/6] VideoStudio AI (Puerto 8001 - arrancar en PC principal si hace falta)
start "" "http://100.84.60.82:8001"

echo [5/6] Comentarista X (Puerto 8000 - arrancar en PC principal si hace falta)
start "" "http://100.84.60.82:8000"

echo [6/6] Certificado Humano (Produccion)
start "" "https://human-certified.vercel.app/"

echo.
echo Listo.
timeout /t 3 >nul
