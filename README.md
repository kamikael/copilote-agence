### harhcitecture du projet
backend/
│
├── app/
│   ├── main.py
│   │   → Point d’entrée FastAPI (routes, middlewares, sécurité)
│
│   ├── config.py
│   │   → Variables d’environnement (JWT, DB, secrets, OAuth)
│
│   ├── database.py
│   │   → Connexion PostgreSQL + session SQLAlchemy
│
│   ├── models/
│   │   ├── user.py
│   │   │   → Utilisateur (OWNER, MEMBER), info globale
│   │   ├── user_session.py
│   │   │   → Sessions actives, refresh tokens, audit sécurité
│   │   ├── password_reset.py
│   │   │   → Réinitialisation mot de passe
│   │   ├── equipe.py
│   │   │   → Équipes d’utilisateurs
│   │   ├── demande_equipe.py
│   │   │   → Invitations / demandes pour rejoindre une équipe
│   │   ├── agent.py
│   │   │   → Rattachement agent → client
│   │   ├── client.py
│   │   │   → Entreprises clientes
│   │   ├── plateforme.py
│   │   │   → Type de plateforme (Meta, Google, LinkedIn)
│   │   ├── compte_plateforme.py
│   │   │   → Comptes connectés par client, token OAuth
│   │   ├── auth_oauth.py
│   │   │   → Gestion des tokens OAuth
│   │   ├── sync_job.py
│   │   │   → Historique des synchronisations données externes
│   │   ├── donnee_plateforme.py
│   │   │   → Leads, campagnes, metrics importés
│   │   ├── lead.py
│   │   │   → Leads / prospects
│   │   ├── lead_event.py
│   │   │   → Historique d’actions sur leads
│   │   ├── relance.py
│   │   │   → Actions de relance
│   │   ├── envoi_relance.py
│   │   │   → Envois réels des relances
│   │   ├── workflow.py
│   │   │   → Automatisation des relances
│   │   ├── campagne.py
│   │   │   → Campagnes marketing / sources leads
│   │   ├── dashboard.py
│   │   │   → Synthèse des métriques par client
│   │   └── automation_toggle.py
│   │       → Activation/désactivation fonctionnalités IA
│
│   ├── schemas/
│   │   ├── auth.py
│   │   │   → Login, register, reset password, tokens JWT
│   │   ├── user.py
│   │   │   → Représentation utilisateur (public / private)
│   │   ├── equipe.py
│   │   │   → Création / affichage équipe
│   │   ├── client.py
│   │   │   → Représentation client, compte plateforme
│   │   ├── lead.py
│   │   │   → Création / mise à jour lead
│   │   ├── relance.py
│   │   ├── campagne.py
│   │   ├── dashboard.py
│   │   ├── automation.py
│   │   └── common.py
│
│   ├── api/
│   │   ├── v1/
│   │   │   ├── auth.py
│   │   │   │   → Login / Logout / Refresh / Reset password
│   │   │   ├── users.py
│   │   │   │   → Gestion utilisateurs (admin / membre)
│   │   │   ├── equipes.py
│   │   │   │   → Création équipe / invitations / demandes
│   │   │   ├── clients.py
│   │   │   ├── agents.py
│   │   │   ├── leads.py
│   │   │   ├── relances.py
│   │   │   ├── campagnes.py
│   │   │   ├── dashboards.py
│   │   │   ├── automations.py
│   │   │   ├── plateformes.py
│   │   │   │   → Connecter compte Meta/Google/LinkedIn
│   │   │   └── health.py
│
│   ├── services/
│   │   ├── auth_service.py
│   │   │   → Login, hash password, JWT, refresh tokens
│   │   ├── user_service.py
│   │   │   → CRUD utilisateurs, rôles
│   │   ├── equipe_service.py
│   │   │   → Invitations, demandes, gestion membres
│   │   ├── client_service.py
│   │   │   → CRUD client + affectation agent
│   │   ├── lead_service.py
│   │   ├── relance_service.py
│   │   ├── campagne_service.py
│   │   ├── dashboard_service.py
│   │   ├── automation_service.py
│   │   ├── plateforme_service.py
│   │   │   → Connexion comptes externes
│   │   └── sync_service.py
│   │       → Planification / exécution sync des données
│
│   ├── utils/
│   │   ├── security.py
│   │   │   → Hash, JWT, permissions, rôles
│   │   ├── password.py
│   │   │   → Hash / verify mot de passe
│   │   ├── token.py
│   │   │   → Création / validation JWT / OAuth tokens
│   │   ├── time.py
│   │   └── helpers.py
│
├── alembic/
│   ├── versions/
│   └── env.py
│
├── .env
│   → Secrets (JWT_SECRET, DB_URL, OAuth secrets)
│
├── requirements.txt
│
└── docker-compose.yml

