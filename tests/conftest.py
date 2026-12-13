"""Démarre l'application sur une copie des données avant chaque test."""

import os
import shutil
import socket
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

import pytest

RACINE = Path(__file__).parent.parent


def port_libre():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


@pytest.fixture
def csv_test(tmp_path):
    return Path(shutil.copy(RACINE / "data_demo.csv", tmp_path / "donnees.csv"))


@pytest.fixture
def url_app(csv_test):
    port = port_libre()
    serveur = subprocess.Popen(
        [sys.executable, "-m", "streamlit", "run", str(RACINE / "app.py"),
         "--server.port", str(port), "--server.headless", "true",
         "--browser.gatherUsageStats", "false"],
        env={**os.environ, "SUIVI_CSV": str(csv_test)},
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    url = f"http://127.0.0.1:{port}"
    try:
        for _ in range(100):
            try:
                urllib.request.urlopen(f"{url}/_stcore/health", timeout=1)
                break
            except OSError:
                time.sleep(0.2)
        else:
            pytest.fail("L'application n'a pas démarré.")
        yield url
    finally:
        serveur.terminate()
        serveur.wait(timeout=10)
