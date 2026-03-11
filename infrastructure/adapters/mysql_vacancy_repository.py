from typing import List, Optional

from sqlalchemy import select
from sqlalchemy.orm import Session

from application.ports.vacancy_repository import VacancyRepositoryPort
from domain.vacancy import Vacancy, VacancyCreate, VacancyStatus
from infrastructure.adapters.database import VacancyModel


class MySQLVacancyRepository(VacancyRepositoryPort):
    def __init__(self, session: Session) -> None:
        self.session = session

    def create(self, vacancy_data: VacancyCreate) -> Vacancy:
        vacancy_model = VacancyModel(
            puesto=vacancy_data.puesto,
            salario=vacancy_data.salario,
            area=vacancy_data.area,
            status=VacancyStatus.PUBLISHED.value,
        )
        self.session.add(vacancy_model)
        self.session.commit()
        self.session.refresh(vacancy_model)
        return self._to_domain(vacancy_model)

    def get_by_id(self, vacancy_id: int) -> Optional[Vacancy]:
        vacancy_model = self.session.get(VacancyModel, vacancy_id)
        if vacancy_model is None:
            return None
        return self._to_domain(vacancy_model)

    def get_all(self) -> List[Vacancy]:
        rows = self.session.execute(
            select(VacancyModel).order_by(VacancyModel.created_at.desc(), VacancyModel.id.desc())
        ).scalars()
        return [self._to_domain(row) for row in rows]

    @staticmethod
    def _to_domain(model: VacancyModel) -> Vacancy:
        return Vacancy(
            id=model.id,
            puesto=model.puesto,
            salario=model.salario,
            area=model.area,
            status=VacancyStatus(model.status),
            created_at=model.created_at,
        )
