from abc import ABC, abstractmethod
from typing import List

from domain.vacancy import PortalPublication, VacancyEvent


class PortalRepositoryPort(ABC):
    @abstractmethod
    def save_publication(self, event: VacancyEvent) -> PortalPublication:
        raise NotImplementedError

    @abstractmethod
    def get_all_publications(self) -> List[PortalPublication]:
        raise NotImplementedError
