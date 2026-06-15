from fastapi import APIRouter
from data import movies
import logging


logger = logging.getLogger(__name__)

router = APIRouter()

@router.get("")
def get_all_movies():
    logger.debug("nvhgvhv")
    return movies

@router.get("/{movie_id}")
def get_by_id(movie_id:int):
    logger.debug("nvhgvhv")
    movie_my = []
    for movie in movies:
        if movie["id"] == movie_id:
            movie_my.append(movie)
    return movie_my

@router.post("")
def creat_movie(id:int,title:str,year:int,genre:str):
    flag = True
    logger.debug("nvhgvhv")
    for movie in movies:
        if movie["id"] == id:
            flag = False
    if flag:
        movies.append({"id":id,
            "title": title,
            "year":year,
            "genre": genre,
            "available": True})
        return "the new movie creat"
    return f"{id} not good"
    

@router.get("/search/year")
def get_movie_year(year):
    y = []
    for movie in movies:
        if movie["year"] == year:
            y.append(movie)
    return y
        

@router.get("/count")
def get_movie_year(year):
    return len(movies)

@router.delete("") 
def delete_all_movie():
    global movies
    movies = []          
    return "all movie delete"