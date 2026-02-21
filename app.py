from flask import Flask, render_template, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
import os

app = Flask(__name__)

# Configuration Base de données (SQLite)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# --- Modèle de Données (La table User) ---
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(120), nullable=False)

# Création de la BDD au démarrage
with app.app_context():
    db.create_all()

# --- Routes ---

@app.route('/')
def index():
    return render_template('index.html')

# API: Inscription (Bouton "Ajout Compte")
@app.route('/api/register', methods=['POST'])
def register():
    data = request.json
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({"status": "error", "message": "Champs manquants"}), 400

    if User.query.filter_by(username=username).first():
        return jsonify({"status": "error", "message": "Utilisateur existe déjà"}), 400

    # Hachage du mot de passe (SÉCURITÉ)
    hashed_pw = generate_password_hash(password, method='pbkdf2:sha256')
    new_user = User(username=username, password_hash=hashed_pw)
    
    db.session.add(new_user)
    db.session.commit()
    
    return jsonify({"status": "success", "message": "Compte ajouté avec succès !"})

# API: Connexion (Bouton "Valider")
@app.route('/api/login', methods=['POST'])
def login():
    data = request.json
    user = User.query.filter_by(username=data.get('username')).first()

    # Vérification sécurisée du hash
    if user and check_password_hash(user.password_hash, data.get('password')):
        return jsonify({"status": "success", "message": "Vous êtes connecté"})
    else:
        return jsonify({"status": "error", "message": "Erreur. Veuillez recommencer."})

if __name__ == '__main__':
    app.run(debug=True)