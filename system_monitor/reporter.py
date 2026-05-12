from __future__ import annotations
from datetime import datetime
from monitor import MesuresSysteme
from utils import date_rapport, ecrire_fichier


def _recommandations(analyse: dict[str, object]) -> list[str]:
    recommandations: list[str] = []
    anomalies = analyse.get("anomalies", [])

    if "Surcharge CPU" in anomalies:
        recommandations.append("Verifier les processus actifs")
    if "RAM saturee" in anomalies:
        recommandations.append("Fermer les applications tres consommatrices")
    if "Disque presque plein" in anomalies:
        recommandations.append("Liberer de l'espace disque")

    if not recommandations:
        recommandations.append("Aucune action immediate necessaire")

    return recommandations


def generer_rapport(  # noqa: PLR0913
    mesures: MesuresSysteme,
    analyse: dict[str, object],
) -> str:
    """Construit le rapport texte final."""
    lignes: list[str] = []

    lignes.append("===== RAPPORT SYSTEME =====")
    lignes.append("")
    lignes.append(f"Date : {date_rapport()}")
    lignes.append("")
    lignes.append(
        f"CPU : {mesures.cpu:.1f}% ({analyse['etat_cpu']})"
    )
    lignes.append(
        f"RAM : {mesures.ram:.1f}% ({analyse['etat_ram']})"
    )
    lignes.append(
        f"Disque : {mesures.disque:.1f}% ({analyse['etat_disque']})"
    )
    lignes.append("")

    lignes.append("Recommandations :")
    for recommandation in _recommandations(analyse):
        lignes.append(f"- {recommandation}")

    lignes.append("")
    anomalies = analyse.get("anomalies", [])
    lignes.append("Anomalies detectees :")
    if anomalies:
        for anomalie in anomalies:
            lignes.append(f"- {anomalie}")
    else:
        lignes.append("- Aucune")

    return "\n".join(lignes) + "\n"


def sauvegarder_rapport(rapport: str, dossier_sortie: str = "rapports") -> str:
    """Sauvegarde le rapport et retourne le chemin genere."""
    horodatage = datetime.now().strftime("%Y%m%d_%H%M%S")
    chemin = f"{dossier_sortie}/rapport_{horodatage}.txt"
    ecrire_fichier(chemin, rapport)
    return chemin
