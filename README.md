# Proyecto Remoto 🌐📱💻

Plataforma y arquitectura de **acceso, monitorización y control remoto** del entorno de desarrollo local (PC Windows 10 Pro, Docker, n8n, Grafana, Bases de Datos y Antigravity) desde dispositivos móviles (Smartphone) y Tablets.

---

## 🎯 Objetivo del Proyecto

Permitir a Guillermo trabajar, supervisar proyectos y dar instrucciones al agente de inteligencia artificial (**Antigravity**) desde fuera de casa utilizando su **teléfono móvil** o una **tablet**, manteniendo una conexión segura, fluida y con la menor fricción posible.

---

## 🗺️ Índice de Documentación

- [01. Análisis y Opciones de Conectividad](file:///d:/OneDrive/04_Desarrollo_proyectos/2026_Proyecto_Remoto/docs/01_Analisis_y_Opciones_Conectividad.md): Estudio técnico detallado de las 4 alternativas (Escritorio Remoto RDP, Tunnels Web, Terminal SSH y Bot de Telegram Bridge).
- [02. Hoja de Ruta e Implementación Recomendada](file:///d:/OneDrive/04_Desarrollo_proyectos/2026_Proyecto_Remoto/docs/02_Hoja_de_Ruta_Implementacion.md): Pasos prácticos para desplegar la solución óptima paso a paso.

---

## 🏗️ Resumen de las 4 Vías de Acceso Remoto

| Modalidad | Mejor Para | Qué Permite Ver / Hacer | Nivel de Complejidad |
|---|---|---|---|
| **1. Escritorio Remoto (RDP + Tailscale)** *(Recomendado para Tablet)* | Tablet (iPad/Android) con teclado/pantalla | Control total idéntico a estar sentado frente al PC: Antigravity IDE completo, chat, diffs, botones de aprobación. | **Bajo** (Windows 10 Pro ya incluye RDP nativo). |
| **2. Red Mesh Segura (Tailscale)** *(Base para todo)* | Móvil y Tablet | Acceso directo a URLs locales: Grafana (`:3000`), n8n (`:5678`), Web de Certificado Humano (`:3001`), etc. Sin abrir puertos. | **Muy Bajo** (Instalar app y loguearse con Google/Microsoft). |
| **3. Terminal SSH Móvil (Termius + SSH)** | Smartphone (conexiones rápidas / baja cobertura) | Ejecución de comandos, git, docker, scripts Python y Antigravity CLI (`agy`) desde el teclado móvil. | **Bajo-Medio** (OpenSSH ya instalado en Windows). |
| **4. Bot Asistente Telegram (Telegram Bridge)** | Smartphone (en movimiento / notas de voz) | Enviar instrucciones por texto o audio a un bot que interactúa con el PC y devuelve estado, capturas y reportes. | **Medio** (Aprovecha n8n y Telegram que ya usas). |

---

## ⚡ Estado Actual del Entorno

- **Sistema Operativo Anfitrión:** Windows 10 Pro (Soporta servidor RDP nativo de alta velocidad).
- **Contenedores Docker Activos:**
  - `timescaledb-db` (Puerto 5432)
  - `n8n-python-local` (Puerto 5678)
  - `grafana-local` (Puerto 3000)
  - `grafana-renderer` (Puerto 8081)
- **Herramientas Disponibles:** OpenSSH (`sshd.exe`), VS Code Tunnels (`code-tunnel.exe`), Antigravity IDE, Python 3, Node.js.
