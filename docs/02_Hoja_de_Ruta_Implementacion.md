# 02. Hoja de Ruta e Implementación Práctica

Esta guía describe el paso a paso ordenado para poner en marcha el acceso remoto sin costes y con la máxima seguridad.

---

## 📅 Fases de Implementación

### 🟢 Fase 1: Preparación del PC de Casa (La Base)

Para que el ordenador esté siempre disponible cuando estés fuera de casa:

1. **Configuración de Energía (Evitar suspensión):**
   - En Windows: *Inicio > Configuración > Sistema > Inicio/apagado y suspensión*.
   - **Pantalla:** Puede apagarse tras 10 o 15 minutos (para ahorrar luz).
   - **Suspender:** Configurar en **"Nunca"** (para que la CPU, la tarjeta de red, Docker y Antigravity sigan encendidos).
2. **Habilitar Escritorio Remoto en Windows 10 Pro:**
   - *Inicio > Configuración > Sistema > Escritorio remoto*.
   - Marcar la casilla **"Habilitar Escritorio remoto"** en **Activado**.
   - Tomar nota del nombre del equipo y de tu usuario de Windows.

---

### 🟢 Fase 2: Configuración de la Red Segura (Tailscale)

1. **En el PC con Windows:**
   - Descargar e instalar Tailscale desde [tailscale.com/download](https://tailscale.com/download).
   - Iniciar sesión (por ejemplo con tu cuenta de Google o Microsoft).
   - Tailscale asignará a tu ordenador una IP privada (ejemplo: `100.80.90.100`) y un nombre reconocible (ejemplo: `pc-guillermo`).
2. **En la Tablet y en el Smartphone:**
   - Descargar la app oficial **Tailscale** desde la App Store (iOS) o Google Play (Android).
   - Iniciar sesión con la **misma cuenta** usada en el PC.
   - Activar el interruptor de conexión (VPN).
   - ¡Listo! En este instante, tu móvil y tu tablet ya "están en la misma red local" que tu PC de casa, sin importar si estás en la calle con 4G/5G o en otra red Wi-Fi.

---

### 🟢 Fase 3: Conexión desde la Tablet (Acceso Total a Antigravity)

1. **Instalar la aplicación de Escritorio Remoto:**
   - Instalar **RD Client** (de Microsoft Corporation) en tu tablet (iPad o Android).
2. **Añadir el PC:**
   - Pulsar en el icono `+` (Añadir equipo).
   - En **Nombre de equipo / PC Name**, introducir la IP de Tailscale de tu PC (ej: `100.80.90.100`).
   - En **Cuenta de usuario**, introducir tu usuario de Windows y contraseña (o dejarlo para que te la pida al conectar).
3. **Comprobación:**
   - Al pulsar sobre el equipo, se abrirá la sesión de Windows en la tablet.
   - Podrás abrir **Antigravity IDE**, escribirle al agente, revisar los cambios en el editor y tener la experiencia completa de desarrollo con pantalla táctil, lápiz o teclado.

---

### 🟢 Fase 4: Conexión Web a Docker desde Móvil y Tablet

Con Tailscale encendido en el teléfono móvil, abre el navegador (Chrome, Safari) y prueba estas direcciones:

- **Grafana (Cuadros de mandos de energía):**
  `http://<IP-Tailscale>:3000`
- **n8n (Automatización y orquestación):**
  `http://<IP-Tailscale>:5678`
- **Tus aplicaciones Web Next.js (cuando estén corriendo en dev):**
  `http://<IP-Tailscale>:3001`

---

### 🟡 Fase 5: Acceso Ligero para Smartphone (SSH y Telegram)

1. **Terminal Móvil (Termius):**
   - Habilitar el servicio `OpenSSH Server` en Windows 10 Pro (ya instalado en `C:\WINDOWS\System32\OpenSSH\sshd.exe`).
   - Conectar desde la app **Termius** en el móvil vía SSH a la IP de Tailscale.
   - Permite lanzar `docker restart`, ejecutar scripts de sincronización o usar herramientas de consola.
2. **Canal de Control por Telegram (Opcional):**
   - Desarrollar un flujo en n8n o un script puente para recibir comandos rápidos o notas de voz en Telegram, interactuar con el sistema y devolverte respuestas resumidas directamente a tu chat personal.
