from pathlib import Path
import base64
from bs4 import BeautifulSoup

HTML_IN = Path("/home/matheus/Documentos/Mestrado/Modelagem Computacional/Seminario/neural_ode_numerical/src/apresentacao_neural_ode_com_imagens_template.html")
HTML_OUT = Path("/home/matheus/Documentos/Mestrado/Modelagem Computacional/Seminario/neural_ode_numerical/src/apresentacao_neural_ode_v2.html")

PLOTS_DIR = Path("/home/matheus/Documentos/Mestrado/Modelagem Computacional/Seminario/neural_ode_numerical/outputs/neural_ode_pipe/plots")

MIME = {
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".svg": "image/svg+xml",
}

def encode_image(path):
    ext = path.suffix.lower()

    if ext not in MIME:
        raise ValueError(f"Formato não suportado: {ext}")

    encoded = base64.b64encode(path.read_bytes()).decode("utf-8")
    return f"data:{MIME[ext]};base64,{encoded}"

html = HTML_IN.read_text(encoding="utf-8")
soup = BeautifulSoup(html, "html.parser")

imgs = soup.find_all("img", attrs={"data-embed": True})

for img in imgs:
    filename = img["data-embed"]
    img_path = PLOTS_DIR / filename

    if not img_path.exists():
        print(f"[ERRO] não encontrada: {img_path}")
        continue

    img["src"] = encode_image(img_path)
    del img["data-embed"]

    print(f"[OK] embutida: {filename}")

HTML_OUT.write_text(str(soup), encoding="utf-8")

print(f"\nHTML final: {HTML_OUT.resolve()}")