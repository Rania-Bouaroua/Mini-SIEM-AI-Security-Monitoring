# db_config.py
"""Configuration MySQL lue depuis les variables d'environnement (aucun identifiant dans le code).

Variables : MYSQL_HOST (127.0.0.1), MYSQL_PORT (3307), MYSQL_USER (authuser), MYSQL_DATABASE (authdb)
et MYSQL_PASSWORD (obligatoire, la même valeur que celle passée à Docker Compose).
"""
import os


def get_mysql_config():
    password = os.getenv("MYSQL_PASSWORD")
    if not password:
        raise RuntimeError("Variable d'environnement MYSQL_PASSWORD manquante (voir README, étape 3).")
    return {
        "host": os.getenv("MYSQL_HOST", "127.0.0.1"),
        "port": int(os.getenv("MYSQL_PORT", "3307")),
        "user": os.getenv("MYSQL_USER", "authuser"),
        "password": password,
        "database": os.getenv("MYSQL_DATABASE", "authdb"),
    }
