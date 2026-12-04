from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_readex_pro_font_and_license_are_bundled():
    font = ROOT / "assets" / "fonts" / "ReadexPro[HEXP,wght].ttf"
    license_file = ROOT / "assets" / "fonts" / "OFL-ReadexPro.txt"
    assert font.is_file()
    assert font.stat().st_size > 100_000
    assert license_file.is_file()
    assert "SIL OPEN FONT LICENSE" in license_file.read_text(encoding="utf-8").upper()


def test_readex_pro_is_registered_and_included_in_project_manifest():
    app_source = (ROOT / "topolab" / "app.py").read_text(encoding="utf-8")
    manifest = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    assert "ReadexPro[HEXP,wght].ttf" in app_source
    assert 'QFont("Readex Pro" if language_controller.isRtl else "Plus Jakarta Sans")' in app_source
    assert "assets/fonts/ReadexPro[HEXP,wght].ttf" in manifest
    assert "assets/fonts/OFL-ReadexPro.txt" in manifest
