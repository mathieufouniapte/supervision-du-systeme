from __future__ import annotations

import os
import platform
import shutil
import time
from dataclasses import dataclass

from utils import executer_commande


@dataclass
class MesuresSysteme:
    cpu: float
    ram: float
    disque: float


def _cpu_linux() -> float:
    """Calcule l'utilisation CPU via /proc/stat (Linux)."""

    def lire_cpu() -> tuple[int, int]:
        with open("/proc/stat", "r", encoding="utf-8") as fichier:
            premiere_ligne = fichier.readline().strip().split()
        valeurs = [int(v) for v in premiere_ligne[1:]]
        total = sum(valeurs)
        idle = valeurs[3] + valeurs[4] if len(valeurs) > 4 else valeurs[3]
        return total, idle

    total_1, idle_1 = lire_cpu()
    time.sleep(0.25)
    total_2, idle_2 = lire_cpu()

    total_delta = total_2 - total_1
    idle_delta = idle_2 - idle_1
    if total_delta <= 0:
        return 0.0
    utilisation = 100.0 * (1.0 - (idle_delta / total_delta))
    return round(max(0.0, min(100.0, utilisation)), 1)


def _ram_linux() -> float:
    """Calcule l'utilisation RAM via /proc/meminfo."""
    mem_total = 0
    mem_available = 0

    with open("/proc/meminfo", "r", encoding="utf-8") as fichier:
        for ligne in fichier:
            if ligne.startswith("MemTotal:"):
                mem_total = int(ligne.split()[1])
            elif ligne.startswith("MemAvailable:"):
                mem_available = int(ligne.split()[1])

    if mem_total == 0:
        return 0.0

    utilise = mem_total - mem_available
    return round((utilise / mem_total) * 100, 1)


def _cpu_windows() -> float:
    """Calcule l'utilisation CPU via WMIC (Windows)."""
    sortie = executer_commande(["wmic", "cpu", "get", "loadpercentage", "/value"])
    if not sortie:
        return 0.0

    for ligne in sortie.splitlines():
        if "LoadPercentage" in ligne and "=" in ligne:
            _, valeur = ligne.split("=", maxsplit=1)
            try:
                return round(float(valeur.strip()), 1)
            except ValueError:
                return 0.0
    return 0.0


def _ram_windows() -> float:
    """Calcule l'utilisation RAM via WMIC (Windows)."""
    sortie = executer_commande(
        ["wmic", "OS", "get", "FreePhysicalMemory,TotalVisibleMemorySize", "/value"]
    )
    if not sortie:
        return 0.0

    libre = None
    total = None
    for ligne in sortie.splitlines():
        if "=" not in ligne:
            continue
        cle, valeur = ligne.split("=", maxsplit=1)
        cle = cle.strip()
        valeur = valeur.strip()
        if cle == "FreePhysicalMemory":
            libre = valeur
        elif cle == "TotalVisibleMemorySize":
            total = valeur

    try:
        libre_kb = float(libre) if libre is not None else 0.0
        total_kb = float(total) if total is not None else 0.0
    except ValueError:
        return 0.0

    if total_kb <= 0:
        return 0.0

    utilise = total_kb - libre_kb
    return round((utilise / total_kb) * 100, 1)


def _disque_local() -> float:
    """Mesure l'utilisation du disque sur le lecteur courant."""
    usage = shutil.disk_usage(os.getcwd())
    return round((usage.used / usage.total) * 100, 1)


def collecter_mesures() -> MesuresSysteme:
    """Collecte CPU/RAM/Disque avec fallback basique."""
    systeme = platform.system().lower()

    if systeme == "linux":
        cpu = _cpu_linux()
        ram = _ram_linux()
    elif systeme == "windows":
        cpu = _cpu_windows()
        ram = _ram_windows()
    else:
        cpu = 0.0
        ram = 0.0

    disque = _disque_local()
    return MesuresSysteme(cpu=cpu, ram=ram, disque=disque)


def analyser_mesures(
    mesures: MesuresSysteme,
    seuil_cpu: float = 80.0,
    seuil_ram: float = 80.0,
    seuil_disque: float = 90.0,
) -> dict[str, object]:
    """Analyse les mesures et identifie les anomalies."""
    anomalies: list[str] = []

    etat_cpu = "normal"
    etat_ram = "normal"
    etat_disque = "normal"

    if mesures.cpu >= seuil_cpu:
        etat_cpu = "critique"
        anomalies.append("Surcharge CPU")

    if mesures.ram >= seuil_ram:
        etat_ram = "critique"
        anomalies.append("RAM saturee")

    if mesures.disque >= seuil_disque:
        etat_disque = "critique"
        anomalies.append("Disque presque plein")

    return {
        "etat_cpu": etat_cpu,
        "etat_ram": etat_ram,
        "etat_disque": etat_disque,
        "anomalies": anomalies,
    }
