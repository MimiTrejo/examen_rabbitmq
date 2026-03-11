from typing import List, Optional

from application.ports.event_publisher import VacancyEventPublisherPort
from application.ports.vacancy_repository import VacancyRepositoryPort
from domain.vacancy import Vacancy, VacancyCreate, VacancyEvent


class VacancyService:
    def __init__(
        self,
        vacancy_repository: VacancyRepositoryPort,
        event_publisher: VacancyEventPublisherPort,
    ) -> None:
        self.vacancy_repository = vacancy_repository
        self.event_publisher = event_publisher

    def create_vacancy(self, vacancy_data: VacancyCreate) -> Vacancy:
        vacancy = self.vacancy_repository.create(vacancy_data)
        event = VacancyEvent(
            vacancy_id=vacancy.id,
            puesto=vacancy.puesto,
            salario=vacancy.salario,
            area=vacancy.area,
            status=vacancy.status,
            created_at=vacancy.created_at,
        )
        self.event_publisher.publish_vacancy_created(event)
        return vacancy

    def list_vacancies(self) -> List[Vacancy]:
        return self.vacancy_repository.get_all()

    def get_vacancy(self, vacancy_id: int) -> Optional[Vacancy]:
        return self.vacancy_repository.get_by_id(vacancy_id)
