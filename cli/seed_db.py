"""
Script pour peupler la base de données avec des données de test
Usage: python scripts/seed_db.py
"""
import asyncio
import sys
from pathlib import Path
from datetime import datetime, timedelta
import random

sys.path.insert(0, str(Path(__file__).parent.parent))

from app.database import AsyncSessionLocal
from app.services import (
    user_service,
    equipe_service,
    client_service,
    lead_service,
)


FIRST_NAMES = ["Marie", "Jean", "Sophie", "Pierre", "Emma", "Lucas", "Léa", "Thomas"]
LAST_NAMES = ["Martin", "Bernard", "Dubois", "Thomas", "Robert", "Richard", "Petit", "Durand"]
COMPANIES = ["TechCorp", "InnoSolutions", "DataPro", "WebAgency", "CloudFirst", "AILabs"]
SECTORS = ["Technologie", "Finance", "E-commerce", "SaaS", "Marketing", "Consulting"]
SOURCES = ["Facebook Ads", "Google Ads", "LinkedIn", "Website", "Referral", "Cold Email"]


async def seed_database():
    """Peupler la base avec des données de test"""
    print("=== Seeding Database ===\n")
    
    async with AsyncSessionLocal() as db:
        try:
            # 1. Créer un owner
            print("1. Création du owner...")
            owner = await user_service.create_user(
                db=db,
                full_name="Admin Test",
                email="admin@test.com",
                password="password123",
                role_global="OWNER",
                statut="ACTIVE"
            )
            print(f"   ✅ Owner créé: {owner.email}")
            
            # 2. Créer une équipe
            print("\n2. Création de l'équipe...")
            equipe = await equipe_service.create_equipe(
                db=db,
                nom="Équipe Test",
                owner_id=owner.id
            )
            print(f"   ✅ Équipe créée: {equipe.nom}")
            
            # 3. Créer des membres
            print("\n3. Création de 3 membres...")
            members = []
            for i in range(3):
                member = await user_service.create_user(
                    db=db,
                    full_name=f"Membre {i+1}",
                    email=f"membre{i+1}@test.com",
                    password="password123",
                    role_global="MEMBER",
                    statut="ACTIVE"
                )
                # Ajouter à l'équipe
                await equipe_service.add_member_to_equipe(
                    db=db,
                    equipe_id=equipe.id,
                    user_id=member.id
                )
                members.append(member)
            print(f"   ✅ {len(members)} membres créés et ajoutés à l'équipe")
            
            # 4. Créer des clients
            print("\n4. Création de 5 clients...")
            clients = []
            for i in range(5):
                client = await client_service.create_client(
                    db=db,
                    nom=f"Client {COMPANIES[i]}",
                    email=f"contact@{COMPANIES[i].lower()}.com",
                    entreprise=COMPANIES[i],
                    secteur=random.choice(SECTORS),
                    site_web=f"https://{COMPANIES[i].lower()}.com",
                    statut="ACTIF" if i < 3 else "PROSPECT",
                    created_by_id=owner.id
                )
                clients.append(client)
            print(f"   ✅ {len(clients)} clients créés")
            
            # 5. Créer des leads
            print("\n5. Création de 20 leads...")
            leads_count = 0
            for client in clients[:3]:  # Seulement pour 3 clients
                for i in range(random.randint(5, 10)):
                    first_name = random.choice(FIRST_NAMES)
                    last_name = random.choice(LAST_NAMES)
                    
                    lead = await lead_service.create_lead(
                        db=db,
                        client_id=client.id,
                        user_id=owner.id,
                        full_name=f"{first_name} {last_name}",
                        email=f"{first_name.lower()}.{last_name.lower()}@example.com",
                        phone=f"+336{random.randint(10000000, 99999999)}",
                        company=random.choice(COMPANIES),
                        sector=random.choice(SECTORS),
                        source=random.choice(SOURCES),
                        status=random.choice(["NEW", "CONTACTED", "QUALIFIED", "CONVERTED", "LOST"]),
                        score=random.randint(0, 100),
                        intent=random.choice(["LOW", "MEDIUM", "HIGH"])
                    )
                    leads_count += 1
            print(f"   ✅ {leads_count} leads créés")
            
            print("\n✅ Database seeding completed successfully!")
            print("\n📊 Summary:")
            print(f"   - 1 Owner (admin@test.com)")
            print(f"   - 3 Members (membre1-3@test.com)")
            print(f"   - 1 Team")
            print(f"   - {len(clients)} Clients")
            print(f"   - {leads_count} Leads")
            print(f"\n🔐 Password for all users: password123")
            
        except Exception as e:
            print(f"\n❌ Erreur: {str(e)}")
            raise


if __name__ == "__main__":
    asyncio.run(seed_database())