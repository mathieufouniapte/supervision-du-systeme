# system_monitor

Solution simple et basique de monitoring systeme en Python.

## Fonctionnalites

- collecte CPU (%), RAM (%), disque (%)
- analyse via seuils critiques
- generation d'un rapport texte lisible
- mode execution unique ou mode boucle (simulation scheduling)

## Architecture

- `main.py` : point d'entree et orchestration
- `monitor.py` : collecte et analyse des donnees systeme
- `reporter.py` : generation et sauvegarde du rapport
- `utils.py` : fonctions utilitaires

## Prerequis

- Python 3.10+
- aucune dependance externe

## Utilisation

Depuis le dossier `system_monitor` :

```bash
python main.py
```

Mode boucle (toutes les 60 secondes par defaut) :

```bash
python main.py --boucle
```

Avec intervalle et dossier de sortie personnalises :

```bash
python main.py --boucle --intervalle 30 --sortie rapports
```

## Seuils par defaut

- CPU critique : >= 80%
- RAM critique : >= 80%
- Disque critique : >= 90%

Ces seuils peuvent etre ajustes dans la fonction `analyser_mesures` de `monitor.py`.
