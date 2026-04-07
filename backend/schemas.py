from pydantic import BaseModel

class EligibilityRequest(BaseModel):
    age: int
    gender: str
    donation_count: int
    days_since_last_donation: int

class EligibilityResponse(BaseModel):
    eligible: int

class DemandResponse(BaseModel):
    forecasted_demand: float
