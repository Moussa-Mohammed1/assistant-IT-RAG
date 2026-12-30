from pathlib import Path
import urllib.request

DATA_DIR = Path("data")
PDF_URL = "https://messervices.cyber.gouv.fr/documents-guides/guide_hygiene_informatique_anssi.pdf"
OUTPUT_PATH = DATA_DIR / "guide_hygiene_informatique_anssi.pdf"


def download_anssi_guide() -> Path:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if OUTPUT_PATH.exists():
        print(f"Already exists: {OUTPUT_PATH}")
        return OUTPUT_PATH

    print(f"Downloading from {PDF_URL}...")
    urllib.request.urlretrieve(PDF_URL, OUTPUT_PATH)
    size_kb = OUTPUT_PATH.stat().st_size / 1024
    print(f"Saved to {OUTPUT_PATH} ({size_kb:.1f} KB)")
    return OUTPUT_PATH


if __name__ == "__main__":
    download_anssi_guide()