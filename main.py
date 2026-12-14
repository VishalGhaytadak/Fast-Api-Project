from pathlib import Path

from fastapi import FastAPI, Request,HTTPException,status
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarlettHTTPException
from schema import CreatePost,ResponsePost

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
@app.get("/post",response_model=list[ResponsePost])
def get_post():
    return posts

@app.post("/api/posts",response_model=ResponsePost,status_code=status.HTTP_201_CREATED)
def create_post(post:CreatePost):
    new_id=max(p["id"] for p in posts) + 1 if posts else 1

    new_post ={
        "id":new_id,
        "title":post.title,
        "author":post.author,
        "content":post.content,
        "date_posted":"April 23 2025",
    }
    posts.append(new_post)
    return new_post

@app.get("/post/{post_id}",response_model=ResponsePost)
def get_post_by_id(request: Request, post_id: int):
    for post in posts:
        if post["id"] == post_id:
            return templates.TemplateResponse(
                request,
                "post.html",
                {
                    "post": post,
                    "posts": posts,
                    "title": post["title"][:50],
                },
            )

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Post not available",
    )                   

@app.get("/api/posts/{post_id}")
def get_post(post_id:int):
    for post in posts:
        if post.get("id")==post_id:
            return post
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Page not found")



@app.exception_handler(StarlettHTTPException)
def general_http_exception_handler(request:Request,exception:StarlettHTTPException):
    message=(
    exception.detail
    if exception.detail
    else "An error occurred . Please check your request and try again"
    )
    if request.url.path.startswith("/api"):
        return JSONResponse(
            status_code=exception.status_code,
            content={"detail":message},
        )

    return templates.TemplateResponse(
        request,
        "error.html",
        {
            "status_code":exception.status_code,
            "title":exception.status_code,
            "message":message,

        },
        status_code=exception.status_code,
    ) 

### RequestValidationError Handler
@app.exception_handler(RequestValidationError)
def validation_exception_handler(request: Request, exception: RequestValidationError):
    if request.url.path.startswith("/api"):
        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            content={"detail": exception.errors()},
        )
    return templates.TemplateResponse(
        request,
        "error.html",
        {
            "status_code": status.HTTP_422_UNPROCESSABLE_CONTENT,
            "title": status.HTTP_422_UNPROCESSABLE_CONTENT,
            "message": "Invalid request. Please check your input and try again.",
        },
        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
    )