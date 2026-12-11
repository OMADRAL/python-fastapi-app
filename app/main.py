from fastapi import FastAPI

from .config import settings

app = FastAPI(
    title=settings.APP_NAME,
    debug=settings.DEBUG
)


@app.get("/")
def root():
    return {"message": "the server is now active"}


@app.get("/health")
def health():
    return {"ok": True}

@app.get("/about")
def about():
    return {"application": settings.APP_NAME}


@app.get("/medicine")
def get_medicine():
    return {"message": "Bonjour de Oumaima - version 2"}

