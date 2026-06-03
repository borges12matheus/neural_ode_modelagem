from pathlib import Path
from PIL import Image
import PIL.JpegImagePlugin
import PIL.PdfImagePlugin
from playwright.sync_api import sync_playwright

html_path = Path("/home/matheus/Documentos/Mestrado/Modelagem Computacional/Seminario/neural_ode_numerical/src/apresentacao_neural_ode_com_imagens_template.html").resolve()
out_dir = Path("/home/matheus/Documentos/Mestrado/Modelagem Computacional/Seminario/neural_ode_numerical/outputs/slides")
out_dir.mkdir(exist_ok=True)

pdf_path = Path("/home/matheus/Documentos/Mestrado/Modelagem Computacional/Seminario/neural_ode_numerical/outputs/apresentacao_final.pdf").resolve()

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1920, "height": 1080})
    page.goto(f"file://{html_path}", wait_until="networkidle")

    page.wait_for_timeout(3000)

    total_slides = page.locator(".slide").count()

    images = []

    for i in range(total_slides):
        page.evaluate("""
        (index) => {
            document.querySelectorAll('.slide').forEach((s, i) => {
                s.classList.toggle('active', i === index);
                s.style.display = i === index ? 'flex' : 'none';
            });
        }
        """, i)

        page.wait_for_timeout(800)

        png_path = out_dir / f"slide_{i+1:02d}.png"
        page.screenshot(path=str(png_path), full_page=True)

        img = Image.open(png_path).convert("RGB")
        images.append(img)

    browser.close()

images[0].save(
    pdf_path,
    "PDF",
    save_all=True,
    append_images=images[1:],
    resolution=150.0
)

print(f"PDF gerado em: {pdf_path}")