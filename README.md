# Proyecto Remoto 🌐📱💻

Plataforma y arquitectura de **acceso, monitorización y control remoto** del entorno de desarrollo local (PC Windows 10 Pro, Docker, n8n, Grafana, Bases de Datos, Robot Organizador y Antigravity) desde dispositivos móviles (Smartphone) y Tablets (iPad / Android).

---

## 🎯 Objetivo del Proyecto

Permitir a Guillermo trabajar, supervisar proyectos, dar instrucciones a los agentes de inteligencia artificial y gestionar la cola de tareas del **Robot Organizador** desde casa o fuera de casa utilizando su **teléfono móvil** o un **iPad / tablet**, manteniendo una conexión segura, fluida y con la menor fricción posible.

---

## 🗺️ Índice de Documentación

- [01. Análisis y Opciones de Conectividad](docs/01_Analisis_y_Opciones_Conectividad.md): Estudio técnico detallado de las 4 alternativas (Escritorio Remoto RDP, Tunnels Web, Terminal SSH y Bot de Telegram Bridge).
- [02. Hoja de Ruta e Implementación Recomendada](docs/02_Hoja_de_Ruta_Implementacion.md): Pasos prácticos para desplegar la solución óptima paso a paso.
- [03. Estrategia y Esquema de Conexión desde iPad y Tablets](docs/03_Estrategia_Acceso_iPad_Tablets.md): Análisis de viabilidad de App iPad vs PWA, URLs en Wi-Fi local y Tailscale, creación de tareas, seguimiento en tiempo real y scripts de activación.
- [04. Estrategia y Propuesta de Aplicación Móvil](docs/04_Estrategia_Propuesta_App_Movil.md): Revisión del estado actual (PWA `/mobile` ya operativa en `:8002`), arquitectura recomendada (PWA + Tailscale + Telegram), guía de instalación y hoja de ruta evolutiva.

---

## 🏗️ Resumen de las Vías de Acceso Remoto

| Modalidad | Mejor Para | Qué Permite Ver / Hacer | Nivel de Complejidad |
|---|---|---|---|
| **1. Web App / PWA (Robot de Gestión :8002)** *(Recomendado para iPad/Tablet)* | iPad y Tablets en casa o fuera | Crear tareas, ver la cola de ejecución, estado del Watchdog y progreso en tiempo real a pantalla completa. | **Muy Bajo (1/5)** (Añadir a pantalla de inicio en Safari). |
| **2. Escritorio Remoto (RDP + Tailscale)** | iPad con teclado / PC secundario | Control total idéntico a estar sentado frente al PC: Antigravity IDE completo, chat, diffs, botones de aprobación. | **Bajo (1/5)** (Windows 10 Pro ya incluye RDP nativo). |
| **3. Red Mesh Segura (Tailscale)** *(Base para todo)* | Móvil y Tablet | Acceso directo a URLs locales: Robot (`:8002`), Grafana (`:3000`), n8n (`:5678`), Certificado Humano (`:3001`). Sin abrir puertos. | **Muy Bajo** (Instalar app y loguearse con Google/Microsoft). |
| **4. Terminal SSH Móvil (Termius + SSH)** | Smartphone (conexiones rápidas / baja cobertura) | Ejecución de comandos, git, docker, scripts Python y Antigravity CLI (`agy`) desde el teclado móvil. | **Bajo-Medio** (OpenSSH ya instalado en Windows). |
| **5. Bot Asistente Telegram (Telegram Bridge)** | Smartphone (en movimiento / notas de voz) | Enviar instrucciones por texto o audio a un bot que interactúa con el PC y devuelve estado, capturas y reportes. | **Medio** (Aprovecha n8n y Telegram que ya usas). |

---

## ⚡ Estado Actual del Entorno

- **Sistema Operativo Anfitrión:** Windows 10 Pro (Soporta servidor RDP nativo de alta velocidad).
- **IP Local Wi-Fi (En Casa):** `192.168.1.238`
- **IP Tailscale (Fuera de Casa):** `100.84.60.82` (tail371773.ts.net)
- **Robot de Gestión de Proyectos:** Puerto 8002 activo (`http://192.168.1.238:8002` / `http://100.84.60.82:8002`).
- **Contenedores Docker Activos:**
  - `timescaledb-db` (Puerto 5432)
  - `n8n-python-local` (Puerto 5678)
  - `grafana-local` (Puerto 3000)
  - `grafana-renderer` (Puerto 8081)
- **Herramientas Disponibles:** OpenSSH (`sshd.exe`), VS Code Tunnels (`code-tunnel.exe`), Antigravity IDE, Python 3, Node.js.
