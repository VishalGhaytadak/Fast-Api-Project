# FastAPI Blog

A small blog application built with FastAPI, SQLAlchemy, SQLite, and Jinja2. Visitors can browse posts and author pages; registered users can sign in and create posts. The interface includes responsive layouts and Light, Dark, and System theme options.

## Features

- Server-rendered home, post detail, login, registration, and author-post pages
- User registration with hashed passwords and email-based login
- JWT access tokens for authenticated requests
- Authenticated post creation
- JSON API documented with FastAPI's OpenAPI interface
- Async SQLAlchemy access to a local SQLite database
- Responsive frontend with persisted theme preference

## Requirements

- Python 3.11 or newer
- pip

## Setup

From the project directory, create and activate a virtual environment:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
```

Install the application dependencies:

```powershell
python -m pip install fastapi uvicorn sqlalchemy aiosqlite jinja2 "pydantic[email]" pydantic-settings python-multipart PyJWT "pwdlib[argon2]"
```

Create a `.env` file in the project root and set a secret key:

```dotenv
SECRET_KEY=replace-with-a-long-random-secret
```

Generate a suitable secret with:

```powershell
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

`ALGORITHM` defaults to `HS256`, and `ACCESS_TOKEN_EXPIRE_MINUTES` defaults to `30`. Both can optionally be set in `.env`.

## Run the application

Run the development server from the project root:

```powershell
python -m uvicorn main:app --reload
```

Open the site at <http://127.0.0.1:8000>. Interactive API documentation is available at <http://127.0.0.1:8000/docs>, with the alternative ReDoc interface at <http://127.0.0.1:8000/redoc>.

On startup, the application creates missing tables from the SQLAlchemy models. The SQLite database is `blog.db` in the current project directory. `create_all` does not migrate existing tables when model columns change.

## Main routes

### Web pages

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/` or `/posts` | Home page and post list |
| `GET` | `/posts/{post_id}` | Post detail |
| `GET` | `/users/{user_id}/posts` | Posts by one user |
| `GET` | `/login` | Login form |
| `GET` | `/register` | Registration form |

### API

| Method | Path | Description |
| --- | --- | --- |
| `POST` | `/api/user` | Register a user |
| `POST` | `/api/user/token` | Sign in and receive a JWT |
| `GET` | `/api/user/me` | Get the current user (Bearer token required) |
| `GET` | `/api/user/{user_id}` | Get a public user profile |
| `GET` | `/api/user/{user_id}/posts` | List a user's posts |
| `GET` | `/api/posts` | List posts |
| `GET` | `/api/post/` | List posts |
| `POST` | `/api/post/` | Create a post (Bearer token required) |
| `GET` | `/api/post/{post_id}` | Get a post |
| `PUT` | `/api/post/{post_id}` | Replace a post |
| `PUT` | `/api/post/?post_id={post_id}` | Partially update a post |
| `DELETE` | `/api/post/{post_id}` | Delete a post |

The login endpoint uses OAuth2 form data: send the account email in the `username` field and the password in the `password` field. Post titles are currently limited to 20 characters by the API schema.

To create a post through the API, first sign in and use the returned access token:

```http
POST /api/post/
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "title": "My first post",
  "content": "A story to share."
}
```

## Project layout

```text
.
├── main.py              # FastAPI app, page routes, and startup
├── database.py          # Async SQLite engine and session dependency
├── models.py            # SQLAlchemy user and post models
├── schema.py            # Pydantic request and response schemas
├── auth.py              # Password hashing and JWT helpers
├── config.py            # Environment-backed settings
├── routers/
│   ├── post.py          # Post API routes
│   └── user.py          # User and authentication API routes
├── templates/           # Jinja2 HTML templates
├── static/              # CSS, JavaScript, and static images
├── media/               # Uploaded/user profile images
└── blog.db              # Local SQLite database
```
