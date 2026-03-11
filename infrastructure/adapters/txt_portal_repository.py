import json
from datetime import datetime
from pathlib import Path
from typing import List

from application.ports.portal_repository import PortalRepositoryPort
from domain.vacancy import PortalPublication, VacancyEvent


class TxtPortalRepository(PortalRepositoryPort):
    def __init__(self, file_path: Path) -> None:
        self.file_path = file_path
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        self.file_path.touch(exist_ok=True)

    def save_publication(self, event: VacancyEvent) -> PortalPublication:
        publication = PortalPublication(
            vacancy_id=event.vacancy_id,
            puesto=event.puesto,
            salario=event.salario,
            area=event.area,
            publicado_en=datetime.now(),
        )
        with self.file_path.open("a", encoding="utf-8") as file:
            file.write(publication.model_dump_json() + "\n")
        return publication

    def get_all_publications(self) -> List[PortalPublication]:
        publications: List[PortalPublication] = []
        with self.file_path.open("r", encoding="utf-8") as file:
            for line in file:
                content = line.strip()
                if not content:
                    continue
                publications.append(PortalPublication.model_validate(json.loads(content)))
        publications.sort(key=lambda item: item.publicado_en, reverse=True)
        return publications
