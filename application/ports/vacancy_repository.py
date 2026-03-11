from abc import ABC, abstractmethod
from typing import List, Optional

from domain.vacancy import Vacancy, VacancyCreate


class VacancyRepositoryPort(ABC):
    @abstractmethod
    def create(self, vacancy_data: VacancyCreate) -> Vacancy:
        raise NotImplementedError

    @abstractmethod
    def get_by_id(self, vacancy_id: int) -> Optional[Vacancy]:
        raise NotImplementedError

    @abstractmethod
    def get_all(self) -> List[Vacancy]:
        raise NotImplementedError
