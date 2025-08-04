from fastapi import FastAPI
from scalar_fastapi import get_scalar_api_reference  # type: ignore

from app.routes.notes import notes_router
from app.settings import settings

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    docs_url=settings.DOC_URL,
    redoc_url=settings.REDOC_URL,
)
app.include_router(notes_router)


@app.get("/docs", include_in_schema=False)
async def scalar_html():
    if app.openapi_url is None:
        return {"error": "OpenAPI URL is not set"}
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        title=app.title,
    )
