from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()

BASE_DIR = Path(__file__).resolve().parent
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")

templates = Jinja2Templates(directory=BASE_DIR / "templates")

posts = [
    {
        "id": 1,
        "author": "Dev",
        "title": "Time of JSON",
        "date_posted": "Dec 02 2026",
        "content": "A practical look at working with JSON data in a FastAPI application.",
    },
    {
        "id": 2,
        "author": "Run",
        "title": "Watch of Dev",
        "date_posted": "April 13 2024",
        "content": "Notes and updates from the development process.",
    }
]


@app.get("/", include_in_schema=False)
@app.get("/posts", include_in_schema=False)
def home(request: Request):
    return templates.TemplateResponse(
        request, "home.html", {"posts": posts, "title": "Home"}
    )


@app.get("/home", include_in_schema=False)
def get_layout(request: Request):
    return templates.TemplateResponse(
        request, "layout.html", {"posts": posts, "title": "Layout"}
    )