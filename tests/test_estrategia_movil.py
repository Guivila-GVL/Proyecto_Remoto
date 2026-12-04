from pathlib import Path
import json
import subprocess
import sys
import urllib.request


PROJECT_DIR = Path(__file__).resolve().parent.parent


def test_strategy_document_exists_and_has_sections():
    doc = PROJECT_DIR / "docs" / "04_Estrategia_Propuesta_App_Movil.md"
    assert doc.exists(), "Falta docs/04_Estrategia_Propuesta_App_Movil.md"
    content = doc.read_text(encoding="utf-8")
    for expected in [
        "Revisión de lo que Tenemos Hasta Ahora",
        "2026_Proyecto_RobotOrganizador",
        "/mobile",
        "manifest-mobile.json",
        "Propuesta Estratégica",
        "Cómo Empezar a Usarla Hoy Mismo",
        "Hoja de Ruta",
    ]:
        assert expected in content, f"Falta sección/referencia '{expected}' en {doc.name}"


def test_index_readme_and_process_updated():
    readme = (PROJECT_DIR / "README.md").read_text(encoding="utf-8")
    indice = (PROJECT_DIR / "docs" / "00_Indice_Documentacion.md").read_text(encoding="utf-8")
    proceso = (PROJECT_DIR / "docs" / "PROCESO_PROYECTO.md").read_text(encoding="utf-8")

    assert "04_Estrategia_Propuesta_App_Movil.md" in readme
    assert "04_Estrategia_Propuesta_App_Movil.md" in indice
    assert "04_Estrategia_Propuesta_App_Movil.md" in proceso
    assert "/mobile" in proceso


def test_live_mobile_pwa_and_connectivity_script():
    with urllib.request.urlopen("http://127.0.0.1:8002/mobile", timeout=3) as resp:
        assert resp.status == 200
        html = resp.read().decode("utf-8")
        assert "JARVIS Móvil" in html

    with urllib.request.urlopen("http://127.0.0.1:8002/static/manifest-mobile.json", timeout=3) as resp:
        assert resp.status == 200
        manifest = json.loads(resp.read().decode("utf-8"))
        assert manifest.get("start_url") == "/mobile"
        assert manifest.get("display") == "standalone"

    result = subprocess.run(
        [sys.executable, str(PROJECT_DIR / "probar_conectividad_tablet.py")],
        capture_output=True,
        text=True,
        timeout=10,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert "/mobile" in result.stdout
