import enum

class RoleGlobal(str, enum.Enum):
    OWNER = "OWNER"
    MEMBER = "MEMBER"

class UserStatus(str, enum.Enum):
    ACTIVE = "ACTIVE"
    SUSPENDED = "SUSPENDED"

class RoleTeam(str, enum.Enum):
    OWNER = "OWNER"
    AGENT = "AGENT"
    ADMIN = "ADMIN"

class DemandeType(str, enum.Enum):
    INVITATION = "INVITATION"
    DEMANDE = "DEMANDE"

class DemandeStatus(str, enum.Enum):
    PENDING = "PENDING"
    ACCEPTED = "ACCEPTED"
    REJECTED = "REJECTED"

class PlatformName(str, enum.Enum):
    META = "META"
    GOOGLE = "GOOGLE"
    LINKEDIN = "LINKEDIN"

class AccountStatus(str, enum.Enum):
    CONNECT = "ACTIVE"
    EXPIRED = "INACTIVE"
    REVOKED = "REVOKED"

class SyncType(str, enum.Enum):
    LEADS = "PENDING"
    RUNNING = "RUNNING"
    FAILED = "FAILED"
    SUCCESS = "SUCCESS"

class dataStatus(str, enum.Enum):
    LEAD = "LEAD"
    AD = "AD"
    METRIC = "METRIC"