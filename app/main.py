from sqlmodel import SQLModel
from fastapi import FastAPI, Body, Path
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field
from app.config.db import engine
from app.models import User, Account, AccountUser, GhostUser, Category, Expense
from app.controllers.user import user_router
from app.controllers.auth import auth_router
from app.controllers.ghost_user import ghost_user_router
from app.controllers.category import category_router
from app.controllers.expense import expense_router

app = FastAPI()

class Movie(BaseModel):
    id: int
    title: str = Field(max_length=100, min_length=10)
    category: str
    overview: str
    release_date: str

app.include_router(user_router)
app.include_router(auth_router)
app.include_router(ghost_user_router)
app.include_router(category_router)
app.include_router(expense_router)

@app.get("/")
async def read_root():
    return {"Hello": "World"}

@app.get("/movies")
async def get_movies():
    return HTMLResponse("<h1>Movies Page</h1><p>Welcome to the movies page!</p>")

@app.get("/movies/{movie_id}")
async def get_movie(movie_id: int = Path(gt=0)):
    return HTMLResponse(f"<h1>Movie {movie_id}</h1><p>This is movie number {movie_id}.</p>")

@app.get("/movies/")
async def get_movies_by_category(category: str):
    return HTMLResponse(f"<h1>Category: {category}</h1><p>This is the {category} category.</p>")

@app.post("/movies")
async def create_movie(movie: Movie):
    return {"message": "Movie created successfully", "movie": movie}