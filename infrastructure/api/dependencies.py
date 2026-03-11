from fastapi import Depends
from sqlalchemy.orm import Session

from application.services.portal_service import PortalService
from application.services.vacancy_service import VacancyService
from core.config import settings
from infrastructure.adapters.database import get_db_session
from infrastructure.adapters.mysql_vacancy_repository import MySQLVacancyRepository
from infrastructure.adapters.rabbitmq_event_publisher import RabbitMQVacancyEventPublisher
from infrastructure.adapters.txt_portal_repository import TxtPortalRepository


def get_vacancy_service(session: Session = Depends(get_db_session)) -> VacancyService:
    return VacancyService(
        vacancy_repository=MySQLVacancyRepository(session),
        event_publisher=RabbitMQVacancyEventPublisher(),
    )


def get_portal_service() -> PortalService:
    return PortalService(TxtPortalRepository(settings.PORTAL_FILE))
