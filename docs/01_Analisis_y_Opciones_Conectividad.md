# 01. Análisis Técnico y Opciones de Conectividad Remota

Este documento detalla las diferentes opciones técnicas para conectarse desde un **teléfono móvil** o una **tablet** al ordenador principal (Windows 10 Pro) para interactuar con **Antigravity**, supervisar contenedores Docker y controlar el desarrollo.

---

## 🧭 El Desafío y los Dos Escenarios de Uso

Trabajar fuera de casa presenta dos casos de uso muy diferentes:

1. **Escenario Tablet (iPad o Tablet Android):**
   - Pantalla mediana/grande (10" a 13").
   - Posibilidad de ratón, trackpad o teclado externo.
   - **Objetivo:** Experiencia de trabajo completa, casi idéntica a estar en el escritorio: ver el código, chatear con Antigravity en el panel lateral, revisar *diffs* visuales, aceptar cambios y ver los tableros de Grafana y n8n.

2. **Escenario Móvil (Smartphone):**
   - Pantalla pequeña (5" a 6.7"), teclado táctil, a menudo en movimiento con una sola mano.
   - El escritorio completo de Windows resulta incómodo o requiere excesivo zoom.
   - **Objetivo:** Enviar instrucciones rápidas, pedir al asistente que realice una tarea ("*revisa si terminó el backup*", "*ejecuta el script de energía*"), consultar el estado de Docker o ver un gráfico web rápido.

---

## 🔒 1. La Capa Fundamental: Red Mesh Segura (Zero-Trust)

Para conectar tu móvil o tablet al PC de casa cuando estés con datos móviles (4G/5G) o en una red Wi-Fi externa:

> [!CAUTION]
> **Nunca abras puertos RDP (puerto 3389) ni SSH directamente en el router hacia internet sin VPN.** Los bots de internet escanean continuamente puertos abiertos intentando ataques de fuerza bruta.

### La Solución Estándar: **Tailscale**
- **¿Qué es?** Una red privada virtual (VPN) cifrada basada en el protocolo moderno **WireGuard**.
- **Ventajas:**
  - **Cero configuración de router:** Funciona a través de CGNAT, routers domésticos y cortafuegos sin abrir ningún puerto.
  - **Gratis:** 100% gratuito para uso personal (hasta 3 usuarios y 100 dispositivos).
  - **IP fija privada interna:** Tu PC recibe una IP fija (por ejemplo, `100.85.20.10`).
  - **MagicDNS:** Puedes acceder al PC escribiendo simplemente `http://mi-pc:3000` o `http://mi-pc:5678` desde el navegador de tu móvil o tablet.
  - **Aplicaciones nativas:** Disponible en iOS (iPhone/iPad), Android, Windows y macOS con un solo toque para encender o apagar.

---

## 🖥️ 2. Comparativa de Opciones Técnicas

### 🔹 Opción A: Escritorio Remoto Nativo (Microsoft Remote Desktop + Tailscale)
*(La opción reina para Tablet)*

Windows 10 Pro incluye de fábrica el servidor de **Escritorio Remoto (RDP)**. Microsoft tiene aplicaciones oficiales excelentes y gratuitas en la App Store (iOS/iPadOS) y Google Play Store (Android).

- **Cómo funciona:**
  1. Activas "Escritorio remoto" en la configuración de Windows 10 Pro.
  2. Conectas la tablet a tu red Tailscale.
  3. Abres la app **RD Client** de Microsoft en la tablet e introduces la IP de Tailscale de tu PC.
- **Ventajas:**
  - **100% de la experiencia Antigravity:** Ves la interfaz original de Antigravity IDE tal como la dejaste, con sus paneles, botones de confirmación, terminales y extensiones.
  - **Rendimiento ultra fluido:** El protocolo RDP de Microsoft transmite comandos gráficos optimizados (no comprime video plano como TeamViewer, sino que es hiperrápido y consume pocos datos).
  - **Soporte de resolución nativa:** Adapta la resolución de Windows a la pantalla de tu tablet con soporte de gestos táctiles y puntero inteligente.
- **Inconvenientes:**
  - En un teléfono móvil pequeño puede resultar denso si no usas zoom para leer texto pequeño.

---

### 🔹 Opción B: VS Code Tunnels / Servidor Web en Navegador
*(Acceso directo mediante navegador web)*

Tu PC ya cuenta con `code-tunnel.exe` instalado en el directorio de VS Code.

- **Cómo funciona:**
  - En el PC se ejecuta el túnel: `code tunnel`.
  - Microsoft genera un enlace seguro (`https://vscode.dev/tunnel/<nombre-de-tu-pc>`).
  - Desde el navegador de cualquier móvil o tablet (Safari, Chrome) abres esa URL y se carga un editor web conectado al sistema de archivos y terminal de tu casa.
- **Ventajas:**
  - No requiere instalar apps de escritorio remoto en el dispositivo cliente.
  - La interfaz se adapta al navegador web.
- **Inconvenientes con Antigravity:**
  - El editor web de VS Code ejecuta extensiones ligeras de la web. Sin embargo, las funciones propietarias de **Antigravity IDE** (como el panel interactivo de chat del agente, la inspección de artefactos y herramientas nativas de escritorio) están integradas en la aplicación de escritorio local y pueden no estar disponibles en el entorno web ligero de `vscode.dev`.

---

### 🔹 Opción C: Terminal SSH + Antigravity CLI (`agy`) con Termius
*(La opción más ligera y rápida para Smartphone)*

Tu PC con Windows 10 Pro ya tiene instalado el servicio `sshd.exe` (OpenSSH Server).

- **Cómo funciona:**
  1. Se habilita el servicio OpenSSH en Windows.
  2. En el móvil instalas **Termius** (la mejor app de terminal para iOS y Android, con teclado táctil extendido para flechas, Ctrl, Tab y atajos).
  3. Te conectas por SSH al PC a través de Tailscale.
  4. Puedes ejecutar `docker ps`, levantar o reiniciar contenedores, lanzar scripts de Python y usar **Antigravity CLI** (`agy`).
- **Ventajas:**
  - Consume casi cero batería y poquísimos datos móviles.
  - Funciona incluso con cobertura 3G mínima en el metro o carretera.
  - Acceso total a la terminal de PowerShell y Docker.
- **Inconvenientes:**
  - Basado en texto / terminal (no hay interfaz visual de ratón).

---

### 🔹 Opción D: Bot Asistente en Telegram (Telegram Bridge)
*(Interacción conversacional 100% nativa de móvil)*

Dado que ya tienes experiencia integrando flujos de Telegram en **n8n** y usas bots para tus proyectos de vídeos y energía:

- **Cómo funciona:**
  - Creas un bot de Telegram privado (ej: `@GuillermoDevBot`) autorizado exclusivamente para tu usuario de Telegram.
  - El bot puede estar orquestado mediante **n8n** (que ya corre en tu Docker) o mediante un script en segundo plano en Python.
  - Le envías un mensaje de texto o una **nota de voz** desde la app de Telegram en el móvil:
    - *"¿Cómo va la base de datos de energía?"* -> El bot responde con un resumen de los últimos registros.
    - *"Reinicia el contenedor de Grafana"* -> El bot ejecuta el comando y te confirma.
    - *"Lanza la tarea de generación"* -> El bot ejecuta el script y te envía el resultado o un archivo generado.
- **Ventajas:**
  - La interfaz de mensajería es la más cómoda del mundo para el móvil.
  - Puedes usar dictado o notas de voz sobre la marcha.
  - Permite recibir alertas proactivas (cuando un script termine con éxito o si ocurre un fallo).
- **Inconvenientes:**
  - Requiere diseñar los comandos específicos que el bot sabrá interpretar.

---

### 🔹 Opción E: Acceso directo a las Aplicaciones Web locales
*(Grafana, n8n y desarrollos web)*

Una vez que Tailscale está activo en tu PC y en tu móvil/tablet, tus contenedores locales son accesibles instantáneamente desde el navegador del móvil:

- **Grafana:** `http://100.x.y.z:3000` (Puedes ver tus gráficos de energía en tiempo real en la pantalla del móvil).
- **n8n:** `http://100.x.y.z:5678` (Puedes supervisar flujos y dispararlos manualmente).
- **Web de Certificado Humano / Proyectos:** `http://100.x.y.z:3001` (Puedes probar y ver cómo queda la web en un navegador móvil real).

---

## 💡 Recomendación Estratégica ("La Combinación Ganadora")

En lugar de elegir una sola herramienta, la mejor solución es un **enfoque combinado por niveles**:

```mermaid
graph TD
    subgraph Dispositivos_Remotos [Tus Dispositivos Móviles]
        Tablet[Tablet iPad / Android]
        Phone[Smartphone Móvil]
    end

    subgraph Red_Segura [Capa de Red Segura Zero-Trust]
        Tailscale[Tailscale Mesh VPN]
    end

    subgraph PC_Casa [PC Windows 10 Pro en Casa]
        RDP[Escritorio Remoto Windows RDP]
        DockerServ[Servicios Docker: Grafana 3000, n8n 5678]
        SSHServ[OpenSSH Server / CLI]
        AntigravityApp[Antigravity IDE]
        TelegramBot[Bot Telegram / Webhooks n8n]
    end

    Tablet -->|Tailscale| RDP
    RDP --> AntigravityApp
    Tablet -->|Tailscale / Navegador| DockerServ

    Phone -->|Telegram App| TelegramBot
    Phone -->|Tailscale / Navegador| DockerServ
    Phone -->|Tailscale / Termius| SSHServ
    Phone -.->|Emergencias| RDP
```

1. **Para la Tablet:** **Tailscale + Microsoft Remote Desktop (RDP)**.
   - Tendrás Antigravity IDE completo en tus manos, pudiendo programar, revisar y aprobar cambios con comodidad total.
2. **Para el Móvil:**
   - **Navegador + Tailscale:** Para abrir Grafana y tus webs en cualquier momento.
   - **Telegram:** Para consultas rápidas, órdenes de ejecución y alertas.
   - **Termius (SSH):** Para reiniciar algún servicio o comprobaciones técnicas directas.
