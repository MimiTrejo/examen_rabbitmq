from typing import List

from application.ports.portal_repository import PortalRepositoryPort
from domain.vacancy import PortalPublication


class PortalService:
    def __init__(self, portal_repository: PortalRepositoryPort) -> None:
        self.portal_repository = portal_repository

    def list_publications(self) -> List[PortalPublication]:
        return self.portal_repository.get_all_publications()
