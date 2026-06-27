from enum import Enum

class LoanType(Enum):
    PERSONAL = "PERSONAL"
    HOME = "HOME"
    VEHICLE = "VEHICLE"
    BUSINESS = "BUSINESS"
    GOLD = "GOLD"


class LoanStatus(Enum):
    PENDING = "PENDING"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"
    ONGOING = "ONGOING"
    COMPLETED = "COMPLETED"


class RiskRating(Enum):
    VERY_LOW_RISK = "VERY_LOW_RISK"
    LOW_RISK = "LOW_RISK"
    MODERATE_RISK = "MODERATE_RISK"
    HIGH_RISK = "HIGH_RISK"
    VERY_HIGH_RISK = "VERY_HIGH_RISK"


class CustomerLoanDecision(Enum):
    ACCEPTED = "ACCEPTED"
    REJECTED = "REJECTED"


class CollateralStatus(Enum):
    SUFFICIENT = "SUFFICIENT"
    IN_SUFFICENT = "IN_SUFFICENT"
    NOT_APPLICABLE = "NOT_APPLICABLE"