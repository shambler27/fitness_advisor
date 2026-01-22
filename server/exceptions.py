from fastapi import Request, FastAPI
from fastapi.responses import JSONResponse
from server.utils.exception_util import AppException
import logging

logger = logging.getLogger(__name__)

def register_exception_handler(app: FastAPI):
    @app.exception_handler(AppException)
    async def app_exception_handler(request: Request, exc: AppException):
        return JSONResponse(
            status_code=exc.status_code,
            content={"error": exc.message}
        )
    
    @app.exception_handler(Exception)
    async def unexpected_exception_handler(request: Request, exc: Exception):
        logger.error("Unexpected error occurred", exc_info=exc)

        return JSONResponse(
            status_code=500,
            content={"error": "Internal server error"}
        )