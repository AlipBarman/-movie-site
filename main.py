from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import requests
from sqlalchemy import create_engine, Column, Integer, String, Float, Text, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime

# Database setup
engine = create_engine("sqlite:///movies.db")
Base = declarative_base()
SessionLocal = sessionmaker(bind=engine)

class Review(Base):
    __tablename__ = "reviews"
    id = Column(Integer, primary_key=True)
    movie_id = Column(Integer)
    movie_title = Column(String)
    author = Column(String)
    content = Column(Text)
    rating = Column(Float)
    created_at = Column(DateTime, default=datetime.now)

Base.metadata.create_all(engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

TMDB_API_KEY = "459eee7881cc8e898bbd7fc661789e36"
BASE_URL = "https://api.themoviedb.org/3"

@app.get("/")
def home():
    return {"message": "Movie Site API চলছে!"}

@app.get("/movies/popular")
def get_popular_movies(page: int = 1):
    url = f"{BASE_URL}/movie/popular?api_key={TMDB_API_KEY}&language=en-US&page={page}"
    response = requests.get(url)
    return response.json()

@app.get("/movies/search")
def search_movies(query: str):
    url = f"{BASE_URL}/search/movie?api_key={TMDB_API_KEY}&query={query}"
    response = requests.get(url)
    return response.json()

@app.get("/movies/{movie_id}")
def get_movie_details(movie_id: int):
    url = f"{BASE_URL}/movie/{movie_id}?api_key={TMDB_API_KEY}&append_to_response=videos"
    response = requests.get(url)
    return response.json()
@app.post("/reviews")
def add_review(movie_id: int, movie_title: str, author: str, content: str, rating: float):
    db = SessionLocal()
    review = Review(
        movie_id=movie_id,
        movie_title=movie_title,
        author=author,
        content=content,
        rating=rating
    )
    db.add(review)
    db.commit()
    db.close()
    return {"message": "Review সফলভাবে যোগ হয়েছে!"}

@app.get("/reviews/{movie_id}")
def get_reviews(movie_id: int):
    db = SessionLocal()
    reviews = db.query(Review).filter(Review.movie_id == movie_id).all()
    db.close()
    return reviews