# 04. Estrategia y Propuesta de Aplicación Móvil para Gestión de Proyectos 📱🤖

> **Proyecto:** Proyecto Remoto (`2026_Proyecto_Remoto`)  
> **Tarea de referencia:** #309 — *Revisar qué es lo que tenemos hasta ahora*  
> **Ecosistema objetivo:** Gestión de todos los proyectos vía **Robot Organizador / JARVIS** (`2026_Proyecto_RobotOrganizador`, FastAPI `:8002`)  
> **Fecha de revisión:** 04/12/2026

---

## 1. 🔍 Revisión de lo que Tenemos Hasta Ahora

Tras auditar tanto `2026_Proyecto_Remoto` como `2026_Proyecto_RobotOrganizador` y el servicio activo en el puerto `8002`, **la mayor parte de la base técnica y la primera versión funcional de la app móvil ya están construidas**.

### 1.1. En `2026_Proyecto_Remoto` (Infraestructura, Red y Conectividad)
- **Red Privada Segura (Tailscale):** Documentada y configurada (`100.84.60.82` / `tail371773.ts.net`), permitiendo acceso cifrado WireGuard desde fuera de casa sin abrir puertos en el router.
- **Scripts de Red y Diagnóstico:**
  - `instalar_tailscale.bat`: Instalación/configuración base de Tailscale.
  - `habilitar_acceso_tablet.bat`: Reglas de Firewall de Windows para el puerto `8002`.
  - `activar_escritorio_remoto.bat`: Activación de RDP como respaldo de control total.
  - `probar_conectividad_tablet.py`: Script de comprobación rápida del puerto `:8002` y obtención de IPs (Wi-Fi local y Tailscale).
- **Documentación previa:**
  - `docs/01_Analisis_Opciones_Conectividad.md` (RDP, Tunnels, SSH, Telegram).
  - `docs/02_Hoja_de_Ruta_Implementacion.md` (despliegue por fases).
  - `docs/03_Estrategia_Acceso_iPad_Tablets.md` (análisis PWA vs App Nativa para iPad/Tablet).

### 1.2. En `2026_Proyecto_RobotOrganizador` (Backend, API y PWA Móvil)
- **Estrategia móvil previa documentada:** `docs/ESTRATEGIA_VERSION_MOVIL.md` (Tarea #243), donde se definió el concepto de **«mando a distancia» minimalista** en `/mobile` en lugar de encoger la vista de escritorio (`/`).
- **Servidor ya expuesto en red local y Tailscale:** Los lanzadores `arranque_unificado_pc.py`, `lanzador_escritorio.py` y `run_uvicorn_hidden.py` ya arrancan Uvicorn con `--host 0.0.0.0 --port 8002` (ya no está restringido a `127.0.0.1`).
- **PWA Móvil `/mobile` ya implementada y operativa (`HTTP 200`):**
  - Plantilla dedicada: `app/templates/mobile.html` (título *JARVIS Móvil · Mando a Distancia*).
  - Manifiesto PWA instalable: `app/static/manifest-mobile.json` (`start_url: /mobile`, `display: standalone`, metaetiquetas iOS/Android).
  - **3 pestañas diseñadas para el pulgar:**
    1. **➕ Crear:** Selector de proyecto, caja de texto apta para dictado por voz nativo del teclado móvil, toggles de *Desglosar con IA* y *Lanzar directo a la Cola Global*, y botón `✨ Crear con IA`.
    2. **📋 Cola:** Visualización secuencial de la Cola Global con botones táctiles para reordenar y lanzar.
    3. **📊 Avance:** Progreso en tiempo real (`20% → 50% → 80% → 100%`), estado del Watchdog y controles fijos superiores (`▶ Avanzar`, `⏸ Pausar`, `⏹ Detener`).
- **Notificaciones Push en el Móvil:** El bot de Telegram ya envía avisos automáticos en los hitos `20%`, `50%`, `80%` y `100%` (cierre).

### 1.3. Brechas Detectadas (Qué Falta para Completar la Experiencia)
1. **Desconexión documental y de URLs:** `README.md` y `docs/03_Estrategia_Acceso_iPad_Tablets.md` apuntaban a la raíz `/` con una IP local antigua (`192.168.1.238`, mientras la IP LAN actual es dinámica, ej. `192.168.1.145`), sin destacar la ruta dedicada `/mobile`.
2. **Verificación incompleta:** `probar_conectividad_tablet.py` solo comprobaba `/` y no validaba `/mobile` ni `/static/manifest-mobile.json`.
3. **Interacción rápida sin abrir la app (Fase pendiente):** Falta un puente bidireccional en Telegram (comandos `/crear`, `/cola`, `/avanzar`, `/estado` o notas de voz vía n8n) para operar cuando vas caminando.
4. **Vista de proyectos y resúmenes en móvil (Mejora opcional):** Actualmente `/mobile` se centra en crear tareas y controlar la Cola Global; consultar el detalle/resumen de cada proyecto desde el móvil sería un buen añadido.
5. **Seguridad adicional si algún día se sale de Tailscale:** Hoy la seguridad recae en Tailscale + Firewall privado; si se expusiera por túnel público haría falta PIN/token.

---

## 2. 🏗️ Propuesta Estratégica: Cómo Hacer y Usar la App Móvil

La estrategia óptima para gestionar **todos los proyectos del workspace** desde el smartphone **no es programar una app nativa desde cero** (Flutter/React Native/Swift/Kotlin), sino **consolidar una arquitectura híbrida en 3 capas** apoyada en lo que ya funciona:

| Alternativa | Coste / Esfuerzo | Mantenimiento | Veredicto |
|---|---|---|---|
| **1. PWA `/mobile` sobre Tailscale (Principal)** | **0 € · Ya operativa** | **Mínimo:** Cualquier mejora en FastAPI se refleja al instante en el móvil sin reinstalar. | **✅ RECOMENDADA** |
| **2. Bot Telegram Bidireccional (Complemento)** | **0 € · Esfuerzo bajo-medio** | **Bajo:** Reutiliza n8n + bot actual para dictar notas de voz o consultar `/cola`. | **⭐ COMPLEMENTO IDEAL** |
| **3. Escritorio Remoto RDP (Respaldo)** | **0 € · Ya listo** | **Nulo:** Solo para emergencias o aprobar diffs complejos en Antigravity IDE. | **💻 RESPALDO** |
| **4. App Nativa (Flutter / Swift / Kotlin)** | **99 $/año (Apple) · Semanas** | **Muy alto:** Doble código base, compilación y firma periódica. | **❌ DESCARTADA** |

### Arquitectura Propuesta

```mermaid
flowchart LR
    M["📱 Smartphone (iOS / Android)\nIcono PWA 'JARVIS Móvil'"] -->|"Red cifrada WireGuard\nTailscale (100.84.60.82:8002)\no Wi-Fi local"| API["🖥️ FastAPI :8002\n(0.0.0.0 · Robot Organizador)"]
    API -->|"/mobile + manifest-mobile.json"| PWA["📲 Interfaz Mobile-First\nCrear · Cola · Avance"]
    PWA -->|"API REST existente"| CORE["⚙️ Proyectos · IA · Cola Global · Watchdog"]
    CORE -->|"Hitos 20 / 50 / 80 / 100%"| TG["📩 Telegram Bot"]
    M -.->|"Fase siguiente: voz / comandos"| TG
    TG -.->|"Webhook / n8n"| API
```

---

## 3. 📲 Cómo Empezar a Usarla Hoy Mismo (3 Pasos)

1. **Conectar la red segura en el móvil:**
   - En casa: estar en el mismo Wi-Fi que el PC.
   - Fuera de casa: abrir la app **Tailscale** en el móvil y activar la VPN.
2. **Abrir la App Móvil en el navegador (Safari en iOS / Chrome en Android):**
   - Fuera de casa (recomendado por IP fija): `http://100.84.60.82:8002/mobile`
   - En casa (Wi-Fi local, consultar IP actual con `probar_conectividad_tablet.py`): `http://<IP_LOCAL>:8002/mobile`
3. **Instalar como App a pantalla completa:**
   - **iPhone / iPad (Safari):** Botón *Compartir* → *Añadir a pantalla de inicio* → *JARVIS Móvil*.
   - **Android (Chrome):** Menú `⋮` → *Instalar aplicación* / *Añadir a pantalla de inicio*.

---

## 4. 🗺️ Hoja de Ruta de Evolución Recomendada

| Fase | Estado | Alcance |
|---|---|---|
| **Fase 1: Red y Firewall (`0.0.0.0:8002` + Tailscale)** | ✅ **Completada** | Acceso local y remoto cifrado activo. |
| **Fase 2: PWA `/mobile` MVP (Crear, Cola, Avance)** | ✅ **Completada** | Interfaz móvil dedicada en `:8002/mobile` y `manifest-mobile.json`. |
| **Fase 3: Consolidación y Diagnóstico en Proyecto Remoto** | ✅ **En curso (Tarea #309)** | Inventario real, estrategia unificada, verificación automática de `/mobile` en `probar_conectividad_tablet.py` y tests. |
| **Fase 4: Bot Telegram Bidireccional + Notas de Voz** | 🔜 **Siguiente paso** | Flujo n8n/FastAPI para crear tareas por audio de Telegram (`/crear`, `/cola`, `/avanzar`, `/estado`). |
| **Fase 5: Vista de Proyectos y Seguridad Extra (Opcional)** | 📋 **Backlog** | Pestaña resumen por proyecto en `/mobile` y autenticación por PIN/token si algún día se habilita acceso fuera de Tailscale. |
