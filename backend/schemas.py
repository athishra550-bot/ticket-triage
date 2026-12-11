from typing import Literal
from pydantic import BaseModel, Field, ConfigDict

Category = Literal["Billing", "Bug report", "Account", "Other"]
Priority = Literal["P1", "P2", "P3", "P4"]
Sentiment = Literal["Positive", "Neutral", "Negative", "Frustrated"]
Team = Literal["Payments team", "Technical support", "Account team", "Customer care"]

class TriageRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    text: str = Field(min_length=5, max_length=2000)

class TriageResult(BaseModel):
    category: Category
    priority: Priority
    sentiment: Sentiment
    team: Team
    reply: str = Field(min_length=10, max_length=1200)
    model_mode: Literal["llm", "demo"]
