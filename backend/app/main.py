from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy import text
from .config import get_settings
from .db import Base, SessionLocal, engine
from .routers import admin_gov, ai, auth, domain, staff
from .security import limiter

app = FastAPI(title="InsureAI Enterprise API", version="1.0.0",
              description="Enterprise insurance operating system. Single organisation. AI recommends, a human decides. Synthetic demo data.")

app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
                   allow_credentials=True, allow_methods=["*"], allow_headers=["*"])


@app.middleware("http")
async def rate_limit(request: Request, call_next):
    key = request.client.host if request.client else "unknown"
    if not limiter.allow(key):
        return JSONResponse(status_code=429, content={"error": {"code": "rate_limited", "message": "Too many requests", "details": {}}})
    return await call_next(request)


@app.exception_handler(HTTPException)
async def http_error(request: Request, exc: HTTPException):
    if isinstance(exc.detail, dict) and "error" in exc.detail:
        return JSONResponse(status_code=exc.status_code, content=exc.detail)
    return JSONResponse(status_code=exc.status_code,
                        content={"error": {"code": "error", "message": str(exc.detail), "details": {}}})


@app.exception_handler(RequestValidationError)
async def validation_error(request: Request, exc: RequestValidationError):
    return JSONResponse(status_code=422,
                        content={"error": {"code": "validation_error", "message": "Validation failed",
                                           "details": {"errors": [str(e) for e in exc.errors()]}}})


@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)  # SQLite dev fallback, Alembic for production
    if get_settings().seed_demo:
        from .seed import seed
        db = SessionLocal()
        try:
            seed(db)
        finally:
            db.close()


@app.get("/health", tags=["health"])
def health():
    return {"status": "ok", "service": "insureai-backend", "synthetic_data": get_settings().seed_demo}


@app.get("/health/ready", tags=["health"])
def ready():
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        return {"status": "ready", "database": "ok"}
    except Exception as e:
        return JSONResponse(status_code=503, content={"status": "not_ready", "database": str(e)})


for r in (auth.router, domain.router, staff.router, admin_gov.router, ai.router):
    app.include_router(r, prefix="/api/v1")
