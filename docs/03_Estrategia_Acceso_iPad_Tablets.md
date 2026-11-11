# 03. Estrategia y Esquema de Conexión desde iPad y Tablets 📱🤖

> **Proyecto:** Proyecto Remoto (Infraestructura y Conectividad)  
> **Sistema Objetivo:** Robot de Gestión de Proyectos (FastAPI :8002)  
> **Dispositivos Cliente:** iPad (iPadOS), Tablets Android y Smartphones  
> **Fecha:** Noviembre 2026  

---

## 1. 🎯 Objetivo y Casos de Uso

Permitir a Guillermo interactuar con el **Robot de Gestión de Proyectos** desde su **iPad** (o tablet Android) tanto **dentro de casa (red Wi-Fi local)** como **fuera de casa (red móvil/Tailscale)**, cubriendo los siguientes flujos clave sin necesidad de sentarse físicamente frente a la torre del PC:

1. **Crear nuevas tareas:** Añadir ideas, tareas urgentes o nuevos requerimientos seleccionando proyecto, prioridad y descripción detallada de forma cómoda con teclado táctil o Magic Keyboard / Apple Pencil.
2. **Seguimiento en tiempo real:** Ver el estado del Watchdog (agentes activos, cola global de ejecución, progreso porcentual del 0% al 100% y logs de actividad en vivo).
3. **Revisión de resultados y finalización:** Consultar resúmenes técnicos, fichas de hitos y notificaciones de tareas completadas.

---

## 2. 🔍 Análisis Comparativo: ¿Cómo de complicado es hacer una App?

Se han evaluado las 4 arquitecturas técnicas posibles para llevar el Robot al iPad:

```mermaid
flowchart TD
    subgraph Cliente ["Dispositivo Cliente (iPad / Tablet Android)"]
        A1["Opción 1: PWA / Web App en Pantalla de Inicio<br/>(Recomendada - Complejidad 1/5)"]
        A2["Opción 2: App Nativa / Híbrida<br/>(Flutter/Capacitor - Complejidad 4/5)"]
        A3["Opción 3: Escritorio Remoto RDP<br/>(Microsoft RD Client - Complejidad 1/5)"]
        A4["Opción 4: Telegram Bridge / Bot<br/>(Alertas & Dictado - Complejidad 2/5)"]
    end

    subgraph Red ["Capa de Transporte y Red"]
        NET_LAN["En Casa: Wi-Fi Local (192.168.1.238)"]
        NET_VPN["Fuera de Casa: Tailscale Mesh (100.84.60.82)"]
    end

    subgraph Servidor ["PC Windows 10 Pro (Anfitrión)"]
        S1["Robot de Gestión (FastAPI :8002)"]
        S2["Cola Global & Watchdog de Agentes"]
        S3["Antigravity IDE & Terminales"]
    end

    A1 --> NET_LAN
    A1 --> NET_VPN
    A2 --> NET_LAN
    A2 --> NET_VPN
    A3 --> NET_VPN
    A4 --> S2

    NET_LAN --> S1
    NET_VPN --> S1
    NET_VPN --> S3
```

### Tabla Comparativa de Soluciones

| Criterio | Opción 1: PWA (Pantalla de Inicio iPad) | Opción 2: App Nativa / Híbrida (Capacitor/Flutter) | Opción 3: Escritorio Remoto (RDP) | Opción 4: Telegram Mini App / Bot |
|---|---|---|---|---|
| **Complejidad de Desarrollo** | **Muy Baja (1/5)** — 1-2 horas | **Alta (4/5)** — Semanas | **Mínima (1/5)** — Ya listo | **Media-Baja (2/5)** — 1 día |
| **Coste / Licencias** | **0 €** (Gratuito) | **99 $/año** (Apple Developer Program) + Mac con Xcode | **0 €** (App Microsoft RD gratuita) | **0 €** (Telegram API gratuita) |
| **Experiencia de Usuario** | **App a pantalla completa** con icono, sin barras de Safari, táctil y fluida | Interfaz nativa UIKit/Swift | Pantalla completa idéntica al monitor de Windows | Chat conversacional con botones táctiles |
| **Mantenimiento y Despliegue** | **Cero fricción:** Cualquier cambio en el backend se refleja al instante | Hay que recompilar, firmar binarios e instalar por TestFlight/Sideload | No requiere desarrollo | Requiere mantener scripts del bot |
| **Crear Tareas** | ✅ Excelente (formulario web táctil) | ✅ Excelente | ⚠️ Aceptable (interfaz de escritorio) | ✅ Muy rápido (texto o audio) |
| **Ver Progreso y Cola** | ✅ Excelente (actualización dinámica) | ✅ Excelente | ✅ Total (incluye terminales y IDE) | ⚠️ Solo resúmenes por mensaje |
| **Recomendación** | 🌟 **VÍA PRINCIPAL RECOMENDADA** | ❌ **DESACONSEJADA (Sobreingeniería)** | 💻 **VÍA SECUNDARIA (Control Total)** | 🔔 **VÍA COMPLEMENTARIA (Notificaciones)** |

---

## 3. 🌐 Arquitectura de Red y Direccionamiento

Para que el iPad pueda conectarse al servicio `:8002` del PC anfitrión:

### A. En Casa (Misma red Wi-Fi)
- **Dirección IP del PC en LAN:** `192.168.1.238`
- **Puerto del Servicio:** `8002`
- **URL directa en iPad Safari:** `http://192.168.1.238:8002`
- **Requisitos en el PC:**
  - El servidor FastAPI debe aceptar conexiones en `0.0.0.0` (o mediante túnel/redirección de puertos de Windows `netsh portproxy`).
  - El Firewall de Windows debe tener permitidas las conexiones entrantes al puerto `8002` (perfil Privado/Doméstico).

### B. Fuera de Casa (Red Móvil 4G/5G o Wi-Fi Externa)
- **Tecnología:** Red privada virtual punto a punto **Tailscale** (WireGuard cifrado, sin abrir puertos en el router de casa).
- **IP Tailscale del PC:** `100.84.60.82` (o MagicDNS `tail371773.ts.net`).
- **URL en iPad Safari:** `http://100.84.60.82:8002`
- **Requisito en iPad:** Instalar la app gratuita de Tailscale desde la App Store, iniciar sesión con la misma cuenta y conectar.

---

## 4. 📱 Paso a Paso: Cómo Instalar y Usar la PWA en el iPad

1. **Abrir Safari en el iPad:**
   - Estando en casa conectado al Wi-Fi, navegar a `http://192.168.1.238:8002`.
   - (O si estás fuera con Tailscale activado: `http://100.84.60.82:8002`).

2. **Añadir a la Pantalla de Inicio:**
   - Pulsar el botón **Compartir** (icono de cuadrado con flecha hacia arriba) en la barra superior de Safari.
   - Seleccionar la opción **"Añadir a la pantalla de inicio"** (*Add to Home Screen*).
   - Asignar el nombre: **"Robot de Proyectos"**.
   - Pulsar **"Añadir"**.

3. **Ejecución como App Nativa:**
   - En la pantalla de inicio del iPad aparecerá el icono de la aplicación.
   - Al pulsar sobre él, se abrirá en **modo aplicación independiente (standalone)**, ocultando la barra de direcciones de Safari, los botones de navegación y el pie de página, viéndose exactamente como una aplicación nativa descargada de la App Store.

---

## 5. 🛠️ Acciones Técnicas Realizadas en el Servidor

1. **Soporte PWA en el Frontend:**
   - Se asegura la etiqueta `<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no, viewport-fit=cover">`.
   - Soporte de `<meta name="apple-mobile-web-app-capable" content="yes">` y `<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">` para iPadOS.
   - Manifiesto `manifest.json` con nombre, tema e iconos.

2. **Script de Activación de Red y Firewall:**
   - Creación de `habilitar_acceso_tablet.bat` y `probar_conectividad_tablet.py` en `2026_Proyecto_Remoto`.
   - Configura el Windows Defender Firewall para el puerto TCP `8002` y prepara la escucha en todas las interfaces de red (`0.0.0.0`).

---

## 6. 📅 Plan de Acción y Siguientes Pasos

- [x] **Fase 1:** Análisis arquitectónico y evaluación de viabilidad de App iPad vs PWA.
- [x] **Fase 2:** Documentación técnica integral en repositorio y publicación en OneNote.
- [x] **Fase 3:** Generación de scripts de soporte de red y firewall para acceso desde tablet.
- [ ] **Fase 4 (Operativa):** Cuando Guillermo esté con el iPad en mano, abrir `http://192.168.1.238:8002` en Safari y pulsar "Añadir a pantalla de inicio".
