import uvicorn
from src.config import settings
from src.api.v1.factory import create_app

app = create_app()


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        reload=True,
        host=settings.API_HOST,
        port=settings.API_PORT,
        use_colors=True,
    )

    # from hypercorn.config import Config
    # from hypercorn.asyncio import serve
    # import asyncio

    # config = Config()
    # config.bind = [f"{settings.API_HOST}:{settings.API_PORT}"]
    # config.worker_class = "asyncio"
    # config.workers = 1
    # config.use_reloader = True

    # asyncio.run(serve(app, config))
