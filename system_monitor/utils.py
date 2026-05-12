from __future__ import annotations

import os
import subprocess
from datetime import datetime


def executer_commande(commande: list[str]) -> str | None:
    """Execute une commande systeme et retourne sa sortie texte."""
    try:
        resultat = subprocess.run(
            commande,
            capture_output=True,
            text=True,
            check=True,
            shell=False,
        )
        return resultat.stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return None


def date_rapport() -> str:
    """Retourne la date/heure courante pour les rapports."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def ecrire_fichier(chemin: str, contenu: str) -> None:
    """Ecrit un fichier texte en creant les dossiers si necessaire."""
    dossier = os.path.dirname(chemin)
    if dossier:
        os.makedirs(dossier, exist_ok=True)
    with open(chemin, "w", encoding="utf-8") as fichier:
        fichier.write(contenu)
