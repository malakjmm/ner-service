from fastapi import APIRouter

from analytics.service import analytics_service


router = APIRouter(prefix="/analytics", tags=["analytics"])


@router.get("/summary")
def get_summary():
    return analytics_service.summary()


@router.get("/endpoints")
def get_endpoints():
    return analytics_service.endpoints()


