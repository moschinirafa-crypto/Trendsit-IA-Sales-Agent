
from pydantic import BaseModel, EmailStr, Field


class LeadAnalysis(BaseModel):
    profile: str
    needs: list[str]
    sales_approach: str


class SalesEmail(BaseModel):
    recipient: EmailStr
    subject: str
    greeting: str
    body: str
    call_to_action: str


class SalesOutput(BaseModel):
    lead_name: str
    company: str
    analysis: LeadAnalysis
    email: SalesEmail
    status: str = Field(
        default="ready_for_review"
    )
