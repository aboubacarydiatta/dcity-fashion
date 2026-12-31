# -*- coding: utf-8 -*-
"""
Prépare le site DCITY FASHION pour GitHub Pages.

Dossier de travail attendu (tout dans le même dossier) :
    Boutique.py      <- ce script
    index.html       <- la page du site
    images/          <- les photos des produits (inks.jpg, jul.jpg, pul.jpg...)

Résultat : un dossier "docs" contenant index.html et images/,
prêt à être envoyé sur GitHub.
"""
import re
import shutil
from pathlib import Path

DOSSIER = Path(__file__).parent        # dossier où se trouve ce script
DOCS = DOSSIER / "docs"                # dossier qu'on enverra sur GitHub


def main():
    source = DOSSIER / "index.html"
    if not source.exists():
        raise SystemExit("ERREUR : index.html est introuvable à côté de Boutique.py")

    # 1. On repart d'un dossier docs propre (évite de garder d'anciens fichiers)
    if DOCS.exists():
        shutil.rmtree(DOCS)
    DOCS.mkdir()

    # 2. Copie de la page
    shutil.copy(source, DOCS / "index.html")

    # 3. Copie des photos (si le dossier images existe)
    images = DOSSIER / "images"
    if images.exists():
        shutil.copytree(images, DOCS / "images")
    else:
        print("ATTENTION : dossier 'images' introuvable, les photos ne seront pas affichées.")

    # 4. Vérification : chaque produit avec une photo a-t-il son fichier ?
    #    On lit les lignes  image: "nom"  dans index.html
    html = source.read_text(encoding="utf-8")
    for nom in re.findall(r'image:\s*"([^"]+)"', html):
        fichier = nom if "." in nom else nom + ".jpg"   # même règle que dans la page
        if not (DOCS / "images" / fichier).exists():
            print(f"ATTENTION : photo introuvable -> images/{fichier}")

    print("Site généré dans le dossier : docs")


if __name__ == "__main__":
    main()
