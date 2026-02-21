# Formulaire d'Identification Sécurisé - M1 SSI

## Description
Application web d'authentification réalisée dans le cadre du cours "Sécurité des systèmes d'informations".
L'application permet de créer un compte (stockage sécurisé avec hachage PBKDF2:SHA256) et de se connecter.

## Réalisation Technique
- **Langage Backend** : Python (Flask)
- **Base de données** : SQLite (SQLAlchemy)
- **Frontend** : HTML5, CSS3, JavaScript (Fetch API)

## Installation et Utilisation

1. **Pré-requis** : Avoir Python installé.
2. **Installation des dépendances** :
   ```bash
   pip install flask flask_sqlalchemy