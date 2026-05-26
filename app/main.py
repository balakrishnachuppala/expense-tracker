from fastapi import FastAPI

from app.api.expenses import router as expenses_router


def create_app() -> FastAPI:
    app = FastAPI(title="Expense Tracker", version="0.1.0")
    app.include_router(expenses_router)

    @app.get("/health", tags=["health"])
    def health() -> dict[str, str]:
        return {"status": "ok"}

    return app


app = create_app()
