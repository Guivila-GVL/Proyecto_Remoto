# Arquitectura del Proceso — Proyecto Remoto

> Revisado automáticamente por el Protocolo Centralizado (JARVIS + NotebookLM).
> **Última revisión:** 26/12/2026 13:32 · **Categoría:** Infraestructura & Conectividad · **Servicio:** Sin puerto HTTP dedicado · **Avance:** 5/5 tareas.

## Esquema Visual del Proceso

```mermaid
flowchart TD
    START(["🚀 Inicio · Proyecto Remoto"])
    P1["Paso 1: Red privada segura Tailscale VPN — [Ninguna]"]
    START --> P1
    P2["Paso 2: Escritorio Remoto RDP y Terminal SSH móvil — [Ninguna]"]
    P1 --> P2
    P3["Paso 3: Puente asistente por Telegram — [02_n8n_Antigravity]"]
    P2 --> P3
    P4["Paso 4: Interfaz Móvil PWA (`/mobile`) sobre Tailscale — [Ninguna]"]
    P3 --> P4
    END_NODE(["✅ Cierre y Protocolo Centralizado (Docs · OneNote · NotebookLM · Git · Telegram)"])
    P4 --> END_NODE
```

## Desglose de Etapas, Componentes y Skills

| Paso | Descripción | Componentes / Archivos | Skills |
| :--- | :--- | :--- | :--- |
| **Paso 1: Red privada segura Tailscale VPN** | Conecta PC, tablet y móvil en red malla privada para acceder a servicios locales sin abrir puertos. | `docs/01_Analisis_Opciones_Conectividad.md`, `instalar_tailscale.bat`, `habilitar_acceso_tablet.bat` | `Ninguna` |
| **Paso 2: Escritorio Remoto RDP y Terminal SSH móvil** | Control completo de Antigravity IDE por RDP y ejecución rápida de comandos vía Termius/SSH. | `docs/02_Hoja_de_Ruta_Implementacion.md, activar_escritorio_remoto.bat` | `Ninguna` |
| **Paso 3: Puente asistente por Telegram** | Envío de instrucciones rápidas y consulta de estado del entorno desde el smartphone. | `docs/` | `02_n8n_Antigravity` |
| **Paso 4: Interfaz Móvil PWA (`/mobile`) sobre Tailscale** | Acceso desde smartphone o tablet a la PWA dedicada (`:8002/mobile`) para crear tareas con IA, reordenar la Cola Global, avanzar/pausar ejecución y seguir el progreso en vivo. | `docs/04_Estrategia_Propuesta_App_Movil.md`, `docs/03_Estrategia_Acceso_iPad_Tablets.md`, `probar_conectividad_tablet.py` | `Ninguna` |

## Infografía / Esquema Gráfico (NotebookLM)

![Arquitectura del Proceso](arquitectura_proceso.svg)

<!-- NOTAS_MANUALES_ARQUITECTURA -->
## Notas de Arquitectura y Decisiones

- Este documento se regenera desde `docs/PROCESO_PROYECTO.md` en cada cierre de tarea y se sincroniza con el cuaderno de NotebookLM del proyecto.
