from fastapi import APIRouter, HTTPException
from skills.imbd import  IMDB

router = APIRouter()

@router.get("/hello")
def hello_world_imdb():
    test = IMDB()
    message = test.imdbInitiate("https://www.imdb.com/chart/top/")
    return {"message": message}