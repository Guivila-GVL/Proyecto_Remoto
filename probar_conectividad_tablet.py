import socket
import urllib.request
import json
import sys

def check_local_server():
    print("=== Comprobando Robot de Gestión de Proyectos (:8002) ===")
    endpoints = [
        ("Raíz /", "http://127.0.0.1:8002/"),
        ("PWA Móvil /mobile", "http://127.0.0.1:8002/mobile"),
        ("Manifiesto PWA", "http://127.0.0.1:8002/static/manifest-mobile.json"),
    ]
    all_ok = True
    for label, url in endpoints:
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "TabletConnectivityChecker/1.0"})
            with urllib.request.urlopen(req, timeout=3) as resp:
                print(f"✅ {label} OK (HTTP {resp.status})")
        except Exception as e:
            print(f"❌ Error conectando a {url}: {e}")
            all_ok = False
    return all_ok

def get_network_ips():
    print("\n=== Direcciones IP disponibles para Móvil / Tablet / iPad ===")
    local_ip = "192.168.1.145"
    tailscale_ip = "100.84.60.82"
    
    # Intento de resolución dinámica
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        detected_ip = s.getsockname()[0]
        s.close()
        if detected_ip:
            local_ip = detected_ip
    except Exception:
        pass

    print(f"📍 En Casa (Wi-Fi Local):    http://{local_ip}:8002/mobile")
    print(f"🌍 Fuera de Casa (Tailscale): http://{tailscale_ip}:8002/mobile")
    print(f"🖥️  Escritorio (opcional):    http://{tailscale_ip}:8002/")
    return local_ip, tailscale_ip

if __name__ == "__main__":
    ok = check_local_server()
    get_network_ips()
    if ok:
        print("\n🎉 Servidor activo y listo para enlazar desde iPad o Tablet.")
        sys.exit(0)
    else:
        print("\n⚠️ Servidor no responde en el puerto 8002.")
        sys.exit(1)
