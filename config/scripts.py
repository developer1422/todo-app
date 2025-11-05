# config/scripts.py
import subprocess


def format_code():
    subprocess.run(["poetry", "run", "isort", "."], check=True)
    subprocess.run(["poetry", "run", "black", "."], check=True)
