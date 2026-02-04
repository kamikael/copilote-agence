from pydantic import BaseModel, Field, ConfigDict
from uuid import UUID
from app.utils.time import utc_now
from datetime import datetime, date
from typing import date , Any, List, Literal
from decimal import Decimal


class DashboardRead(BaseModel):
    """Lecture dashboard"""
    model_config = ConfigDict(from_attributes=True)
    
    id: UUID = Field(..., examples=["550e8400-e29b-41d4-a716-446655440000"])
    client_id: UUID = Field(..., examples=["650e8400-e29b-41d4-a716-446655440000"])
    metrics: dict[str, Any] = Field(..., examples=[{
        "total_leads": 1250,
        "qualified_leads": 320,
        "conversion_rate": 25.6,
        "avg_score": 68.5
    }])
    updated_at: datetime = Field(..., examples=["2025-01-03T14:30:00Z"])


class DashboardMetrics(BaseModel):
    """Métriques principales dashboard"""
    total_leads: int = Field(..., ge=0, examples=[1250])
    new_leads_today: int = Field(..., ge=0, examples=[15])
    new_leads_week: int = Field(..., ge=0, examples=[87])
    new_leads_month: int = Field(..., ge=0, examples=[342])
    qualified_leads: int = Field(..., ge=0, examples=[320])
    converted_leads: int = Field(..., ge=0, examples=[82])
    lost_leads: int = Field(..., ge=0, examples=[45])
    conversion_rate: float = Field(..., ge=0, le=100, examples=[25.6])
    avg_lead_score: float = Field(..., ge=0, le=100, examples=[68.5])


class DashboardLeadsByStatus(BaseModel):
    """Répartition leads par statut"""
    new: int = Field(..., ge=0, examples=[230])
    contacted: int = Field(..., ge=0, examples=[450])
    qualified: int = Field(..., ge=0, examples=[320])
    converted: int = Field(..., ge=0, examples=[82])
    lost: int = Field(..., ge=0, examples=[45])


class DashboardLeadsBySource(BaseModel):
    """Répartition leads par source"""
    source: str = Field(..., examples=["Facebook Ads"])
    count: int = Field(..., ge=0, examples=[450])
    percentage: float = Field(..., ge=0, le=100, examples=[36.0])


class DashboardCampagnePerformance(BaseModel):
    """Performance campagnes"""
    campagne_id: UUID = Field(..., examples=["550e8400-e29b-41d4-a716-446655440000"])
    nom: str = Field(..., examples=["Campagne Facebook Q1"])
    canal: str = Field(..., examples=["META"])
    leads: int = Field(..., ge=0, examples=[145])
    conversions: int = Field(..., ge=0, examples=[32])
    spent: Decimal = Field(..., ge=0, examples=[2500.00])
    roi: float = Field(..., examples=[128.5])


class DashboardRelancePerformance(BaseModel):
    """Performance relances"""
    relance_id: UUID = Field(..., examples=["550e8400-e29b-41d4-a716-446655440000"])
    nom: str = Field(..., examples=["Relance Email Janvier"])
    canal: str = Field(..., examples=["EMAIL"])
    sent: int = Field(..., ge=0, examples=[150])
    opened: int = Field(..., ge=0, examples=[85])
    clicked: int = Field(..., ge=0, examples=[28])
    open_rate: float = Field(..., ge=0, le=100, examples=[56.67])
    click_rate: float = Field(..., ge=0, le=100, examples=[18.67])


class DashboardTimeSeriesData(BaseModel):
    """Données chronologiques"""
    date_value: date = Field(..., examples=["2025-01-03"])
    value: int = Field(..., ge=0, examples=[25])


class DashboardOverview(BaseModel):
    """Vue d'ensemble dashboard complète"""
    metrics: DashboardMetrics
    leads_by_status: DashboardLeadsByStatus
    leads_by_source: List[DashboardLeadsBySource]
    top_campagnes: List[DashboardCampagnePerformance]
    recent_relances: List[DashboardRelancePerformance]
    leads_timeline: List[DashboardTimeSeriesData]


class DashboardDateRange(BaseModel):
    """Filtre période dashboard"""
    date_debut: date = Field(..., examples=["2025-01-01"])
    date_fin: date = Field(..., examples=["2025-01-31"])


class DashboardExportRequest(BaseModel):
    """Demande export dashboard"""
    format: Literal["PDF", "EXCEL", "CSV"] = Field(..., examples=["PDF"])
    date_debut: date | None = Field(None, examples=["2025-01-01"])
    date_fin: date | None = Field(None, examples=["2025-01-31"])
    include_charts: bool = Field(default=True, examples=[True])