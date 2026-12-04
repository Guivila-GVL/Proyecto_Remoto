# Mapa de Proceso — Remoto

> Documento vivo estándar del proyecto (`docs/PROCESO_PROYECTO.md`).
> Última actualización: 04/12/2026. Se actualiza cada vez que cambian los pasos, programas o skills implicadas.

## Paso 1: Red privada segura Tailscale VPN
- **Descripción:** Conecta PC, tablet y móvil en red malla privada para acceder a servicios locales sin abrir puertos.
- **Programas / Archivos:** `docs/01_Analisis_Opciones_Conectividad.md`, `instalar_tailscale.bat`, `habilitar_acceso_tablet.bat`
- **Skills utilizadas:** `Ninguna`

## Paso 2: Escritorio Remoto RDP y Terminal SSH móvil
- **Descripción:** Control completo de Antigravity IDE por RDP y ejecución rápida de comandos vía Termius/SSH.
- **Programas / Archivos:** `docs/02_Hoja_de_Ruta_Implementacion.md, activar_escritorio_remoto.bat`
- **Skills utilizadas:** `Ninguna`

## Paso 3: Puente asistente por Telegram
- **Descripción:** Envío de instrucciones rápidas y consulta de estado del entorno desde el smartphone.
- **Programas / Archivos:** `docs/`
- **Skills utilizadas:** `02_n8n_Antigravity`

## Paso 4: Interfaz Móvil PWA (`/mobile`) sobre Tailscale
- **Descripción:** Acceso desde smartphone o tablet a la PWA dedicada (`:8002/mobile`) para crear tareas con IA, reordenar la Cola Global, avanzar/pausar ejecución y seguir el progreso en vivo.
- **Programas / Archivos:** `docs/04_Estrategia_Propuesta_App_Movil.md`, `docs/03_Estrategia_Acceso_iPad_Tablets.md`, `probar_conectividad_tablet.py`
- **Skills utilizadas:** `Ninguna`
