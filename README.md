🚀 Backend API - Architecture du Projet
Ce dépôt contient le coeur logique (Backend) de l'application, développé avec FastAPI. L'architecture suit les principes de séparation des préoccupations (Clean Architecture) pour faciliter la maintenance et le passage à l'échelle.

🛠️ Stack Technique
Framework : FastAPI (Python)

Base de données : PostgreSQL

ORM : SQLAlchemy

Migrations : Alembic

Sécurité : JWT, OAuth2, Passlib (bcrypt)

📂 Structure du Répertoire app/
🏗️ Coeur du Système
main.py : Point d'entrée de l'application. Configuration des routes, middlewares (CORS) et de la sécurité.

config.py : Gestion des variables d'environnement (Secrets, Database URL).

database.py : Configuration de la connexion SQLAlchemy et gestion des sessions.

🗄️ Modèles (Data Layer)
models/ : Définition des tables PostgreSQL via SQLAlchemy.

Authentification : user.py, user_session.py, password_reset.py.

Structure : equipe.py, demande_equipe.py.

Métier : client.py, agent.py, lead.py, campagne.py.

Intégrations : plateforme.py, compte_plateforme.py, auth_oauth.py.

Automatisation : workflow.py, automation_toggle.py, relance.py.

📝 Schémas (Validation Layer)
schemas/ : Modèles Pydantic pour la validation des données entrantes et sortantes (DTO).

auth.py, user.py, client.py, lead.py, etc.

🌐 API (Routing Layer)
api/v1/ : Définition des points de terminaison (endpoints) par domaine.

auth.py : Gestion du cycle de vie des sessions.

plateformes.py : Connexion aux API tierces (Meta, Google, LinkedIn).

health.py : Vérification de l'état du système.

⚙️ Services (Business Logic)
services/ : Contient toute la logique métier complexe.

sync_service.py : Orchestration de la synchronisation des données externes.

auth_service.py : Logique de hachage et génération de tokens.

equipe_service.py : Gestion des rôles et invitations.

🛠️ Utilitaires
utils/ : Fonctions d'aide transversales (Sécurité, manipulation de temps, formatage).

🚀 Installation et Lancement
Avec Docker (Recommandé)
Bash
docker-compose up --build
Installation Manuelle
Environnement virtuel : python -m venv venv

Dépendances : pip install -r requirements.txt

Migrations : alembic upgrade head

Lancement : uvicorn app.main:app --reload

🔒 Variables d'Environnement
Un fichier .env est requis à la racine avec les clés suivantes :

DATABASE_URL : Lien vers l'instance PostgreSQL.

JWT_SECRET : Clé secrète pour la signature des tokens.

OAUTH_CLIENT_ID / SECRET : Pour les connexions plateformes.