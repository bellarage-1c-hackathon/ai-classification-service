from fastapi import APIRouter, Depends
import aiohttp

from app.service.utils import get_token
from app.service.chain import chain
from app.api.schemas import Appeal
from app.config import settings


router = APIRouter(
    prefix="/api/v1",
    tags=["get-classification-endpoints"]
)

@router.post("/get-appeal-classification")
async def get_appeal_classification(
    appeal: Appeal,
    token: str = Depends(get_token)
):
    print(appeal)
    query = f"""
    Заголовок вопроса {appeal.title}

    вопрос: {appeal.text}
    """
    result = chain.get_appeal_category(
        query=query
    )
    print(result)
    return {
        "data": result
    }
