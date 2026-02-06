"""
Script pour nettoyer les sessions expirées
Usage: python scripts/cleanup_sessions.py
"""
import asyncio
import sys
from pathlib import Path
from datetime import datetime

sys.path.insert(0, str(Path(__file__).parent.parent))

from app.database import AsyncSessionLocal
from app.services import auth_service


async def cleanup_expired_sessions():
    """Supprimer toutes les sessions expirées"""
    print("=== Nettoyage des sessions expirées ===\n")
    
    async with AsyncSessionLocal() as db:
        try:
            count = await auth_service.cleanup_expired_sessions(db=db)
            print(f"✅ {count} session(s) expirée(s) supprimée(s)")
        except Exception as e:
            print(f"❌ Erreur: {str(e)}")


if __name__ == "__main__":
    asyncio.run(cleanup_expired_sessions())

    