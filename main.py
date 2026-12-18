from pathlib import Path
from datetime import datetime, timedelta
from send2trash import send2trash
import shutil
import logging


IGNORATE = {"desktop.ini","thumbs.db"}
FOLDER = Path(__file__).parent / "test"
DOCUMENTS = Path.home() / "Documents"
DOWNLOADS = Path.home() / "Downloads"

logging.basicConfig(
    filename = Path(__file__).parent / "automatizare.log",
    level = logging.INFO,
    format = "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    encoding = "utf-8"
)

# Functia sorteaza trece prin folder-ul parinte(eg. Documents) si sorteaza
# fisierele din folder, in functie de tipul lor in alte subfoldere
# eg. "test\a.pdf" -> "test\PDF\a.pdf"
def sorteaza(folder, dry_run = True):

    for f in folder.iterdir():
        if f.name.lower() in IGNORATE or f.name.startswith("~$"):
            continue

        if not f.is_file():
            continue

        tip = f.suffix[1:].upper()  # Eliminam punctul: eg. .txt -> txt

        if not tip:
            tip = "ALTELE"


        destinatie = folder / tip
        tinta = destinatie / f.name

        if tinta.exists():
            logging.warning(f"SARIT: {f.name} exista deja in {tip}")
            continue

        if dry_run:
            logging.info(f"[TEST] As muta: {f.name} -> {tip}")
            continue

        try:
            destinatie.mkdir(exist_ok=True)
            shutil.move(f,tinta)
            logging.info(f"{f.name} -> {tip}")
        except OSError as e:
            logging.error(f"{f.name}: {e}")


def curata(folder, zile = 20, dry_run = True):
    limita = datetime.now() - timedelta(days=zile)

    for f in folder.iterdir():
        if f.name.lower() in IGNORATE or f.name.startswith("~$"):
            continue

        if not f.is_file():
            continue

        info = f.stat()
        data = datetime.fromtimestamp(max(info.st_mtime, info.st_birthtime))

        if data < limita:
            if dry_run:
                logging.info(f"[TEST] As Sterge: {f.name}, {data.strftime("%d/%m/%Y %H:%M")}")
                continue

            try:
                send2trash(f)
                logging.info(f"Sters: {f.name}")
            except OSError as e:
                logging.error(f"{f.name}: {e}")



if __name__ == "__main__":
    logging.info("=== DOCUMENTS ===")
    sorteaza(folder=DOCUMENTS, dry_run=False)
    logging.info("=== DOWNLOADS ===")
    curata(folder=DOWNLOADS, dry_run=False)