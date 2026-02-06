# CRM SaaS API - Backend Multi-Tenant

API backend complète pour un SaaS CRM multi-tenant avec gestion d'équipes, leads, relances, campagnes et intégrations plateformes (Meta, Google, LinkedIn).

## 🚀 Stack Technique

- **Framework**: FastAPI 0.109+
- **Base de données**: PostgreSQL 16 (via Supabase)
- **ORM**: SQLAlchemy 2.0 (async)
- **Driver**: asyncpg
- **Auth**: JWT (access + refresh tokens)
- **Validation**: Pydantic v2
- **Cache**: Redis 7
- **Migration**: Alembic
- **Container**: Docker + Docker Compose

## 📋 Prérequis

- Python 3.11+
- PostgreSQL 16+
- Redis 7+
- Docker & Docker Compose (optionnel)

## 🛠️ Installation

### Option 1: Installation locale
```bash
# Cloner le repository
git clone <repository-url>
cd backend

# Créer un environnement virtuel
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows

# Installer les dépendances
pip install -r requirements.txt

# Copier le fichier d'environnement
cp .env.example .env

# Éditer .env avec vos variables
nano .env  # ou votre éditeur préféré

# Créer la base de données
createdb crm_db

# Appliquer les migrations
alembic upgrade head

# Lancer le serveur
uvicorn app.main:app --reload
```

### Option 2: Docker Compose (recommandé)
```bash
# Cloner le repository
git clone <repository-url>
cd backend

# Copier le fichier d'environnement
cp .env.example .env

# Éditer .env avec vos variables
nano .env

# Lancer tous les services
docker-compose up -d

# Vérifier les logs
docker-compose logs -f api

# Appliquer les migrations
docker-compose exec api alembic upgrade head
```

L'API sera disponible sur: `http://localhost:8000`

## 📚 Documentation API

Une fois le serveur lancé, accédez à:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI JSON**: http://localhost:8000/openapi.json

## 🗄️ Structure du Projet
```
backend/
├── app/
│   ├── api/
│   │   └── v1/
│   │       ├── __init__.py
│   │       ├── auth.py           # Authentification
│   │       ├── users.py          # Gestion utilisateurs
│   │       ├── equipes.py        # Gestion équipes
│   │       ├── clients.py        # Gestion clients
│   │       ├── agents.py         # Gestion agents
│   │       ├── leads.py          # Gestion leads
│   │       ├── relances.py       # Gestion relances
│   │       ├── campagnes.py      # Gestion campagnes
│   │       ├── dashboards.py     # Analytics
│   │       ├── automations.py    # Automatisations
│   │       ├── plateformes.py    # Intégrations OAuth
│   │       └── health.py         # Health checks
│   ├── models/                   # Modèles SQLAlchemy
│   ├── schemas/                  # Schémas Pydantic
│   ├── services/                 # Logique métier
│   ├── utils/                    # Utilitaires
│   ├── config.py                 # Configuration
│   ├── database.py               # Connexion DB
│   └── main.py                   # Point d'entrée FastAPI
├── alembic/                      # Migrations
│   ├── versions/
│   └── env.py
├── tests/                        # Tests
├── .env.example                  # Template variables
├── .gitignore
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
└── README.md
```

## 🔐 Variables d'Environnement

Créez un fichier `.env` à la racine du projet:
```env
# Project
PROJECT_NAME=CRM SaaS API
ENVIRONMENT=development

# Database
DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/crm_db

# JWT
JWT_SECRET_KEY=your-super-secret-key-min-32-chars
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7

# OAuth (optionnel)
META_APP_ID=your-meta-app-id
META_APP_SECRET=your-meta-app-secret
GOOGLE_CLIENT_ID=your-google-client-id
GOOGLE_CLIENT_SECRET=your-google-client-secret
```

Voir `.env.example` pour la liste complète.

## 🔄 Migrations de Base de Données
```bash
# Créer une nouvelle migration
alembic revision --autogenerate -m "Description de la migration"

# Appliquer les migrations
alembic upgrade head

# Revenir en arrière
alembic downgrade -1

# Voir l'historique
alembic history
```

## 🧪 Tests
```bash
# Installer les dépendances de test
pip install pytest pytest-asyncio httpx

# Lancer tous les tests
pytest

# Avec couverture
pytest --cov=app tests/

# Tests spécifiques
pytest tests/test_auth.py
```

## 📡 Endpoints Principaux

### Authentification
- `POST /api/v1/auth/register` - Créer un compte
- `POST /api/v1/auth/login` - Se connecter
- `POST /api/v1/auth/refresh` - Rafraîchir le token
- `POST /api/v1/auth/logout` - Se déconnecter
- `GET /api/v1/auth/me` - Profil utilisateur

### Équipes
- `POST /api/v1/equipes` - Créer une équipe
- `GET /api/v1/equipes/my` - Mon équipe
- `POST /api/v1/equipes/{id}/invite` - Inviter un membre
- `POST /api/v1/equipes/{id}/join` - Demander à rejoindre

### Clients
- `POST /api/v1/clients` - Créer un client
- `GET /api/v1/clients` - Liste des clients
- `GET /api/v1/clients/{id}` - Détails client
- `PATCH /api/v1/clients/{id}` - Modifier client

### Leads
- `POST /api/v1/leads` - Créer un lead
- `GET /api/v1/leads` - Liste des leads (filtrable)
- `GET /api/v1/leads/{id}` - Détails lead
- `POST /api/v1/leads/{id}/enrich` - Enrichir lead
- `POST /api/v1/leads/import` - Import en masse

### Relances
- `POST /api/v1/relances` - Créer une relance
- `GET /api/v1/relances` - Liste des relances
- `POST /api/v1/relances/{id}/launch` - Lancer relance
- `GET /api/v1/relances/{id}/stats` - Statistiques

### Campagnes
- `POST /api/v1/campagnes` - Créer une campagne
- `GET /api/v1/campagnes` - Liste des campagnes
- `GET /api/v1/campagnes/{id}/stats` - Statistiques campagne

### Plateformes
- `GET /api/v1/plateformes` - Plateformes disponibles
- `POST /api/v1/plateformes/oauth/connect` - Connexion OAuth
- `GET /api/v1/plateformes/accounts` - Comptes connectés
- `POST /api/v1/plateformes/sync` - Synchroniser données

## 🔒 Sécurité

### Authentification
- JWT avec access token (30 min) + refresh token (7 jours)
- Hash bcrypt pour les mots de passe
- Sessions multi-devices avec révocation

### Autorisation
- Rôles: OWNER, MEMBER, ADMIN, AGENT
- Multi-tenant: isolation par équipe
- Vérification des permissions à chaque requête

### Protection
- CORS configuré
- Rate limiting (60 req/min par défaut)
- Validation stricte Pydantic v2
- SQL injection protection (SQLAlchemy)
- XSS protection (FastAPI)

## 🚦 Health Checks
```bash
# Simple health check
curl http://localhost:8000/health

# Readiness (avec test DB)
curl http://localhost:8000/ready

# Health check API v1
curl http://localhost:8000/api/v1/health
curl http://localhost:8000/api/v1/health/db
```

## 📊 Monitoring

### Logs
Les logs sont structurés et incluent:
- Timestamp
- Level (INFO, WARNING, ERROR)
- Request method + path
- Response status
- Process time

### Métriques
Headers de réponse:
- `X-Process-Time`: Temps de traitement en secondes

## 🔧 Commandes Utiles
```bash
# Formater le code
black app/

# Linter
flake8 app/

# Type checking
mypy app/

# Créer un superuser (via script)
python scripts/create_superuser.py

# Seed la base de données
python scripts/seed_db.py

# Nettoyer les sessions expirées
python scripts/cleanup_sessions.py
```

## 🐳 Docker
```bash
# Build l'image
docker build -t crm-api .

# Lancer le container
docker run -p 8000:8000 --env-file .env crm-api

# Docker Compose
docker-compose up -d          # Démarrer
docker-compose down           # Arrêter
docker-compose logs -f api    # Logs
docker-compose restart api    # Redémarrer
docker-compose exec api bash  # Shell dans le container
```

## 🌍 Déploiement

### Supabase + Cloud Provider

1. **Créer un projet Supabase**
   - Récupérer l'URL de connexion PostgreSQL
   - Configurer Row Level Security (RLS)

2. **Variables d'environnement**
```env
   ENVIRONMENT=production
   DATABASE_URL=postgresql+asyncpg://...supabase.co:5432/postgres
   JWT_SECRET_KEY=<générer-une-clé-forte>
```

3. **Déployer sur**
   - **Render**: Connecter le repo, définir les variables
   - **Railway**: `railway up`
   - **Fly.io**: `fly launch`
   - **AWS/GCP/Azure**: Utiliser le Dockerfile

4. **Appliquer les migrations**
```bash
   alembic upgrade head
```

## 🤝 Contribution

1. Fork le projet
2. Créer une branche (`git checkout -b feature/AmazingFeature`)
3. Commit (`git commit -m 'Add AmazingFeature'`)
4. Push (`git push origin feature/AmazingFeature`)
5. Ouvrir une Pull Request

## 📝 Licence

MIT License - voir le fichier LICENSE pour plus de détails

## 📞 Support

- **Email**: support@example.com
- **Documentation**: https://docs.example.com
- **Issues**: https://github.com/username/repo/issues

## Quick Start :
- bash# Avec Docker
- cp .env.example .env
- docker-compose up -d
- docker-compose exec api alembic upgrade head
- docker-compose exec api python scripts/seed_db.py

# Sans Docker
- cp .env.example .env
- make install
- make migrate
- make seed
- make dev
# Accès :

- API: http://localhost:8000
- Docs: http://localhost:8000/docs
- Credentials test: admin@test.com / password123