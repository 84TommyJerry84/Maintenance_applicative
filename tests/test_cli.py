import subprocess
import sys
import os

SCRIPT = os.path.abspath("main.py")

def run_cli(*args):
    """Utilitaire pour lancer la CLI et capturer la sortie."""
    cmd = [sys.executable, SCRIPT] + list(args)
    return subprocess.run(cmd, capture_output=True, text=True)

def test_help_message():
    """Vérifie que --help affiche bien un texte d'aide."""
    result = run_cli("--help")
    assert result.returncode == 0
    assert "usage" in result.stdout.lower() or "usage" in result.stderr.lower()

def test_no_arguments():
    """Appel sans argument -> erreur et message d'usage"""
    result = run_cli()
    assert result.returncode != 0 or "usage" in result.stdout.lower() or "usage" in result.stderr.lower()

def test_unknown_command():
    """Commande inconnue -> erreur et message explicite"""
    result = run_cli("unknowncmd")
    assert result.returncode != 0
    assert "unknown" in result.stdout.lower() or "unknown" in result.stderr.lower() or "usage" in result.stdout.lower()

def test_add_missing_description():
    """Commande add sans description -> erreur"""
    result = run_cli("add")
    assert result.returncode != 0
    assert "description" in result.stdout.lower() or "description" in result.stderr.lower()
