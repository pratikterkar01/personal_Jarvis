from fastapi import FastAPI
from controller.webscraping import router as  scraping

from core import router

app = FastAPI(title="Jarvis API",version="1.0")

# Register Route
app.include_router(scraping, prefix="/api")
