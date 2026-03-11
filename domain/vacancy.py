from datetime import datetime
from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field


class VacancyStatus(str, Enum):
    DRAFT = "DRAFT"
    PUBLISHED = "PUBLISHED"


class Vacancy(BaseModel):
    id: int
    puesto: str
    salario: float = Field(gt=0)
    area: str
    status: VacancyStatus = VacancyStatus.PUBLISHED
    created_at: datetime

    model_config = {"use_enum_values": True}


class VacancyCreate(BaseModel):
    puesto: str = Field(min_length=3, max_length=120)
    salario: float = Field(gt=0)
    area: str = Field(min_length=2, max_length=120)


class VacancyEvent(BaseModel):
    vacancy_id: int
    puesto: str
    salario: float
    area: str
    status: VacancyStatus
    created_at: datetime


class PortalPublication(BaseModel):
    vacancy_id: int
    puesto: str
    salario: float
    area: str
    publicado_en: datetime
    origen: str = "rabbitmq"


class PortalPublicationLine(BaseModel):
    raw_line: str
    publication: Optional[PortalPublication] = None
