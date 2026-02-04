from pydantic import BaseModel
from enum import Enum
from typing import Optional
from datetime import date


class JobStatus(str, Enum):
    applied = "applied"
    interview = "interview"
    offered = "offered"
    rejected = "rejected"


class JobCreate(BaseModel):
    company: str
    role: str
    status: JobStatus = JobStatus.applied
    applied_date: Optional[date] = None
