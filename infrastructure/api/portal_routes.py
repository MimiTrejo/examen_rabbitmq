from typing import List

from fastapi import APIRouter, Depends

from application.services.portal_service import PortalService
from domain.vacancy import PortalPublication
from infrastructure.api.dependencies import get_portal_service


router = APIRouter(prefix="/api/internal-portal", tags=["Portal Interno"])


@router.get("/", response_model=List[PortalPublication])
def list_internal_publications(
    service: PortalService = Depends(get_portal_service),
) -> List[PortalPublication]:
    return service.list_publications()
