from abc import ABC, abstractmethod

from domain.vacancy import VacancyEvent


class VacancyEventPublisherPort(ABC):
    @abstractmethod
    def publish_vacancy_created(self, event: VacancyEvent) -> None:
        raise NotImplementedError
