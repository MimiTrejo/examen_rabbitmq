from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import SQLAlchemyError

from application.services.vacancy_service import VacancyService
from domain.vacancy import Vacancy, VacancyCreate
from infrastructure.api.dependencies import get_vacancy_service


router = APIRouter(prefix="/api/vacancies", tags=["Vacantes"])


@router.post("/", response_model=Vacancy, status_code=status.HTTP_201_CREATED)
def create_vacancy(
    vacancy_data: VacancyCreate,
    service: VacancyService = Depends(get_vacancy_service),
) -> Vacancy:
    try:
        return service.create_vacancy(vacancy_data)
    except SQLAlchemyError as exc:
        raise HTTPException(status_code=500, detail="Error al guardar la vacante en MySQL") from exc
    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail="La vacante se guardo, pero fallo la publicacion en RabbitMQ",
        ) from exc


@router.get("/", response_model=List[Vacancy])
def list_vacancies(
    service: VacancyService = Depends(get_vacancy_service),
) -> List[Vacancy]:
    return service.list_vacancies()

'''
@router.get("/{vacancy_id}", response_model=Vacancy)
def get_vacancy(
    vacancy_id: int,
    service: VacancyService = Depends(get_vacancy_service),
) -> Vacancy:
    vacancy = service.get_vacancy(vacancy_id)
    if vacancy is None:
        raise HTTPException(status_code=404, detail="Vacante no encontrada")
    return vacancy
'''