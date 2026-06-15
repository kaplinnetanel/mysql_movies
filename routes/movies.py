from fastapi import APIRouter
from data import movies


router = APIRouter()

@router.get("")
def get_all_movies():
    return movies

@router.get("/{movie_id}")
def get_by_id(movie_id:int):
    movie_my = []
    for movie in movies:
        if movie["id"] == movie_id:
            movie_my.append(movie)
    return movie_my

@router.post("")
def creat_movie(id:int,title:str,year:int,genre:str):
    flag = True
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
    


