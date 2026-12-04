# FastAPI

A small FastAPI application for managing products, with user registration and
JWT token issuance. It uses SQLAlchemy with a local SQLite database.

## Features

- Product CRUD endpoints
- User registration with Argon2 password hashing
- Login endpoint that issues JWT access tokens
- Interactive API documentation at `/docs`

## Requirements

- Python 3.10 or newer
- pip

## Setup

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

On macOS or Linux, activate it with:

```bash
source .venv/bin/activate
```

Install the project dependencies:

```bash
python -m pip install -r requirements.txt
python -m pip install email-validator python-multipart
```

`email-validator` is used by Pydantic's `EmailStr` fields, and
`python-multipart` is required to parse the login form.

Create a `.env` file in the project root:

```dotenv
SECRET_KEY=replace-this-with-a-long-random-secret
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

Generate a secret locally with:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Keep the `.env` file private; it is excluded from version control.

## Run the application

From the project root, run:

```bash
uvicorn main:app --reload
```

The API is available at `http://127.0.0.1:8000`. Interactive Swagger
documentation is at `http://127.0.0.1:8000/docs`, and ReDoc is at
`http://127.0.0.1:8000/redoc`.

The application creates `products.db` and its tables in the project root when
it starts.

## API endpoints

### Products

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/products/` | List products |
| `GET` | `/products/{product_id}` | Get a product |
| `POST` | `/products/` | Create a product |
| `PUT` | `/products/{product_id}` | Replace a product |
| `PATCH` | `/products/{product_id}` | Update provided product fields |
| `DELETE` | `/products/{product_id}` | Delete a product |

Example product:

```json
{
  "name": "Notebook",
  "price": 4.5,
  "quantity": 10,
  "description": "Lined paper notebook"
}
```

### Authentication

| Method | Path | Description |
| --- | --- | --- |
| `POST` | `/auth/register` | Register with an email and password |
| `POST` | `/auth/token` | Verify credentials and issue an access token |

Registration accepts JSON:

```json
{
  "email": "user@example.com",
  "password": "choose-a-password"
}
```

The token endpoint accepts form data with `username` (use the account email)
and `password`. It returns an `access_token` and `token_type`. Product
endpoints currently do not require authentication.
