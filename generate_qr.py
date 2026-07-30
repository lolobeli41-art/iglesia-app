import qrcode
import sys
import os

def generate_qr(url, filename, label=None):
    qr = qrcode.QRCode(
        version=2,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=12,
        border=3,
    )
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="#1a3a5c", back_color="white")
    img.save(filename)
    print(f" QR generado: {filename}  -> {url}")
    if label:
        print(f"   ({label})")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        base_url = input("Introduce la URL donde estará publicada la app:\n> ").strip()
    else:
        base_url = sys.argv[1].strip()

    base_url = base_url.rstrip("/")

    if not base_url:
        print("Error: no se introdujo ninguna URL.")
        sys.exit(1)

    out_dir = os.path.dirname(os.path.abspath(__file__))
    es_url = f"{base_url}?lang=es"
    en_url = f"{base_url}?lang=en"

    print(f"\n Generando códigos QR para:\n")
    print(f"  Español: {es_url}")
    print(f"  English: {en_url}\n")

    generate_qr(base_url, os.path.join(out_dir, "qr_app.png"), "App (detección automática)")
    generate_qr(es_url, os.path.join(out_dir, "qr_es.png"), "Versión Español")
    generate_qr(en_url, os.path.join(out_dir, "qr_en.png"), "Versión English")

    print(f"\n¡Listo! Los QR están en: {out_dir}")
    print("  - qr_app.png   (detección automática de idioma)")
    print("  - qr_es.png    (fuerza español)")
    print("  - qr_en.png    (fuerza inglés)")
