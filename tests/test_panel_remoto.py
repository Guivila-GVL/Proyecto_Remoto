from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parent.parent
PANEL_PATH = PROJECT_DIR / "Panel_PC_Principal.html"


def test_panel_exists_and_contains_all_11_projects():
    assert PANEL_PATH.exists(), "Falta Panel_PC_Principal.html"
    html = PANEL_PATH.read_text(encoding="utf-8")

    expected_projects = [
        "JARVIS · Gestión de Proyectos",
        "Organizador Familiar",
        "Proyecto Energía (Hub)",
        "Proyecto Automatización (Hub)",
        "Proyecto Prospectiva",
        "Certificado Humano",
        "Proyecto Reactor (CRISOL)",
        "VideoStudio AI",
        "Comentarista X",
        "Gestor de Skills",
        "Proyecto Remoto",
    ]
    for project in expected_projects:
        assert project in html, f"Falta el proyecto '{project}' en Panel_PC_Principal.html"


def test_panel_contains_all_remote_tailscale_and_https_urls():
    html = PANEL_PATH.read_text(encoding="utf-8")

    expected_urls = [
        "https://desktop-jepf068.tail371773.ts.net/",
        "https://desktop-jepf068.tail371773.ts.net/mobile",
        "https://desktop-jepf068.tail371773.ts.net:8443/",
        "https://desktop-jepf068.tail371773.ts.net:8443/papa",
        "https://desktop-jepf068.tail371773.ts.net:8443/mama",
        "https://desktop-jepf068.tail371773.ts.net:8443/paula",
        "https://desktop-jepf068.tail371773.ts.net:8443/guille",
        "http://100.84.60.82:8050",
        "http://100.84.60.82:3000",
        "http://100.84.60.82:8065",
        "http://100.84.60.82:5678",
        "http://100.84.60.82:8070",
        "https://human-certified.vercel.app/",
        "https://crisol-atomico.vercel.app/",
        "http://100.84.60.82:8001",
        "http://100.84.60.82:8000",
        "http://100.84.60.82:8005",
        "https://github.com/Guivila-GVL/Proyecto_Remoto",
        "http://100.84.60.82:8002/api/projects",
    ]
    for url in expected_urls:
        assert url in html, f"Falta la URL '{url}' en Panel_PC_Principal.html"
