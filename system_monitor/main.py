from __future__ import annotations

import argparse
import time

from monitor import analyser_mesures, collecter_mesures
from reporter import generer_rapport, sauvegarder_rapport


def executer_cycle(dossier_sortie: str) -> tuple[str, str]:
    """Execute un cycle: collecte, analyse, rapport."""
    mesures = collecter_mesures()
    analyse = analyser_mesures(mesures)
    rapport = generer_rapport(mesures, analyse)
    chemin = sauvegarder_rapport(rapport, dossier_sortie=dossier_sortie)
    return rapport, chemin


def construire_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Outil simple de monitoring et reporting systeme"
    )
    parser.add_argument(
        "--boucle",
        action="store_true",
        help="Active l'execution continue (monitoring periodique)",
    )
    parser.add_argument(
        "--intervalle",
        type=int,
        default=60,
        help="Delai en secondes entre 2 cycles (mode boucle)",
    )
    parser.add_argument(
        "--sortie",
        type=str,
        default="rapports",
        help="Dossier de sortie des rapports",
    )
    return parser.parse_args()


def main() -> None:
    args = construire_arguments()

    if not args.boucle:
        rapport, chemin = executer_cycle(args.sortie)
        print(rapport)
        print(f"Rapport genere : {chemin}")
        return

    print(f"Monitoring actif toutes les {args.intervalle}s (Ctrl+C pour arreter)")
    while True:
        try:
            rapport, chemin = executer_cycle(args.sortie)
            print(rapport)
            print(f"Rapport genere : {chemin}")
            time.sleep(max(1, args.intervalle))
        except KeyboardInterrupt:
            print("Arret du monitoring.")
            break
        except Exception as exc:
            print(f"Erreur durant le cycle: {exc}")
            time.sleep(max(1, args.intervalle))


if __name__ == "__main__":
    main()
