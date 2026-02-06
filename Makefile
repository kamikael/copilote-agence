.PHONY: help install dev test lint format migrate clean docker-up docker-down seed

 
help:
	@echo "Commandes disponibles:"
	@echo "  make install       - Installer les dépendances"
	@echo "  make dev          - Lancer le serveur en mode développement"
	@echo "  make test         - Lancer les tests"
	@echo "  make lint         - Vérifier le code avec flake8"
	@echo "  make format       - Formater le code avec black"
	@echo "  make migrate      - Appliquer les migrations"
	@echo "  make migration    - Créer une nouvelle migration"
	@echo "  make seed         - Peupler la DB avec des données de test"
	@echo "  make clean        - Nettoyer les fichiers temporaires"
	@echo "  make docker-up    - Lancer avec Docker Compose"
	@echo "  make docker-down  - Arrêter Docker Compose"

install:
	pip install -r requirements.txt

dev:
	uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

test:
	pytest -v

lint:
	flake8 app/

format:
	black app/

migrate:
	alembic upgrade head

migration:
	@read -p "Description de la migration: " desc; \
	alembic revision --autogenerate -m "$$desc"

seed:
	python cli/seed_db.py

superuser:
	python cli/create_superuser.py

cleanup:
	python cli/cleanup_sessions.py

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type f -name "*.coverage" -delete
	rm -rf .pytest_cache
	rm -rf htmlcov

docker-up:
	docker-compose up -d

docker-down:
	docker-compose down

docker-logs:
	docker-compose logs -f api

docker-rebuild:
	docker-compose up -d --build