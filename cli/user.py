"""
Script pour créer un superuser (OWNER)
Usage: python scripts/create_superuser.py
"""
import asyncio
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.database import AsyncSessionLocal
from app.services import user_service


async def create_superuser():
    """Créer un compte superuser interactif"""
    print("=== Création d'un compte OWNER ===\n")
    
    full_name = input("Nom complet: ").strip()
    email = input("Email: ").strip()
    password = input("Mot de passe: ").strip()
    
    if not all([full_name, email, password]):
        print("❌ Tous les champs sont requis")
        return
    
    if len(password) < 8:
        print("❌ Le mot de passe doit contenir au moins 8 caractères")
        return
    
    async with AsyncSessionLocal() as db:
        try:
            user = await user_service.create_user(
                db=db,
                full_name=full_name,
                email=email,
                password=password,
                role_global="OWNER",
                statut="ACTIVE"
            )
            print(f"\n✅ Superuser créé avec succès!")
            print(f"ID: {user.id}")
            print(f"Email: {user.email}")
            print(f"Rôle: {user.role_global}")
        except Exception as e:
            print(f"\n❌ Erreur: {str(e)}")


if __name__ == "__main__":
    asyncio.run(create_superuser())