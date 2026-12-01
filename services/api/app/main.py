import logging
from contextlib import asynccontextmanager
from uuid import uuid4

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException

from app.config import Settings
from app.database import Database
from app.project_repository import ProjectError
from app.project_routes import project_router
from sqlalchemy.exc import OperationalError, InterfaceError, TimeoutError as DBTimeout

VERSION = "0.1.0"
logger = logging.getLogger("electrohome")


def failure(request: Request, status: int, code: str, message: str) -> JSONResponse:
    return JSONResponse(status_code=status, content={"error": {
        "code": code, "message": message, "request_id": request.state.request_id,
    }}, headers={"X-Request-ID": request.state.request_id})


def create_app(settings: Settings | None = None, *, database: Database | None = None) -> FastAPI:
    settings = settings or Settings()
    logging.basicConfig(level=settings.log_level.upper(),
                        format="%(asctime)s %(levelname)s %(name)s %(message)s")
    db = database if database is not None else Database(settings)

    @asynccontextmanager
    async def lifespan(app: FastAPI):
        yield
        db.close()

    app = FastAPI(title="ElectroHome Cloud 3D", version=VERSION, lifespan=lifespan)

    @app.middleware("http")
    async def request_context(request: Request, call_next):
        request.state.request_id = str(uuid4())
        try:
            response = await call_next(request)
        except Exception:
            logger.error("Unexpected request failure request_id=%s", request.state.request_id)
            response = failure(request, 500, "INTERNAL_ERROR", "Internal server error")
        response.headers["X-Request-ID"] = request.state.request_id
        logger.info("request_id=%s method=%s status=%s", request.state.request_id,
                    request.method, response.status_code)
        return response

    @app.exception_handler(HTTPException)
    async def http_error(request: Request, exc: HTTPException):
        response = failure(request, exc.status_code, f"HTTP_{exc.status_code}", "HTTP request failed")
        if exc.headers:
            response.headers.update(exc.headers)
        response.headers["X-Request-ID"] = request.state.request_id
        return response

    @app.exception_handler(RequestValidationError)
    async def validation_error(request: Request, exc: RequestValidationError):
        return failure(request, 422, "VALIDATION_ERROR", "Invalid request data")

    @app.exception_handler(ProjectError)
    async def project_error(request: Request, exc: ProjectError):
        return failure(request, exc.status, exc.code, "Project request failed")

    async def database_error(request: Request, exc: Exception):
        return failure(request, 503, "DATABASE_UNAVAILABLE", "Database not ready")

    for error_type in (OperationalError, InterfaceError, DBTimeout):
        app.add_exception_handler(error_type, database_error)

    app.include_router(project_router(db))

    @app.get("/health", tags=["system"])
    def health():
        return {"status": "ok", "service": "electrohome-api"}

    @app.get("/ready", tags=["system"], responses={503: {"description": "Database unavailable"}})
    def ready(request: Request):
        try:
            db.check()
        except Exception as exc:
            logger.warning("DB readiness failed type=%s request_id=%s", type(exc).__name__,
                           request.state.request_id)
            return failure(request, 503, "DATABASE_UNAVAILABLE", "Database not ready")
        return {"status": "ready", "dependencies": {"postgresql": "ok"}}

    @app.get("/api/v1/version", tags=["system"])
    def version():
        return {"name": "ElectroHome Cloud 3D", "version": VERSION, "phase": "G0.0-G0.1"}

    return app


app = create_app()
