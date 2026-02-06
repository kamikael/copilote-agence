from fastapi import APIRouter
from app.api.v1 import (
    health,
    auth,
    users,
    equipes,
    clients,
    agents,
    leads,
    relances,
    campagnes,
    dashboards,
    automations,
    plateformes,
)

api_router = APIRouter()

# Health & monitoring
api_router.include_router(health.router)

# Authentication & users
api_router.include_router(auth.router)
api_router.include_router(users.router)

# Team management
api_router.include_router(equipes.router)

# Core business
api_router.include_router(clients.router)
api_router.include_router(agents.router)
api_router.include_router(leads.router)

# Marketing & outreach
api_router.include_router(relances.router)
api_router.include_router(campagnes.router)

# Analytics & insights
api_router.include_router(dashboards.router)

# Automation & integrations
api_router.include_router(automations.router)
api_router.include_router(plateformes.router)