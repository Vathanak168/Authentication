# FastAPI JWT Authentication Service

A premium, secure, and robust FastAPI starter template with JSON Web Token (JWT) Authentication, built with SQLite and SQLAlchemy.

---

## 📂 Project Structure

```text
Authentication/
├── .env                  # Environment configuration overrides (secrets, db URL)
├── requirements.txt      # Dependency list
├── app/
│   ├── __init__.py
│   ├── main.py           # Application entrypoint & CORS middleware setup
│   ├── config.py         # Pydantic Settings management
│   ├── database.py       # SQLAlchemy engine & session dependency
│   ├── models.py         # SQLAlchemy database models (User)
│   ├── schemas.py        # Pydantic validation schemas
│   ├── security.py       # Password hashing (Bcrypt) and JWT creation
│   └── routers/
│       ├── __init__.py
│       ├── auth.py       # Registration and standard login endpoints
│       └── users.py      # Current user profile endpoint (JWT Protected)
```

---

## ⚡ Quick Start

### 1. Run the Development Server
Since the virtual environment is already created and dependencies are installed, you can launch the backend using `uvicorn`:

Using PowerShell:
```powershell
.\.venv\Scripts\uvicorn app.main:app --reload
```

Using uv dependency:
```powershell
 uv sync #for install library
 
```


Using CMD:
```cmd
.venv\Scripts\uvicorn app.main:app --reload
```

---

## 🌐 Interactive API Documentation (Swagger UI)

FastAPI automatically generates an interactive documentation page. Once the server is running, navigate to:
👉 **[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)**

From there, you can test all endpoints directly:
1. **Register a User**: Use the `/auth/register` POST endpoint to create a new user.
2. **Authorize (Login)**: Click the green **Authorize** lock button in the top right corner. Enter your username (or email) and password. FastAPI will exchange this for a JWT token, automatically injecting the `Bearer <token>` header into all subsequent requests.
3. **Get Protected Profile**: Test the `/users/me` GET endpoint to verify that your JWT token is decoded successfully and returns your authenticated user profile details.

---

## 🔒 Security Best Practices Implemented

- **Password Hashing**: Plaintext passwords are never stored. We use `passlib` with `bcrypt` to hash passwords securely using a strong salt factor.
- **JWT Verification**: We use HMAC-SHA256 (`HS256`) algorithms to sign tokens. The server decodes the JWT and validates both the signature integrity and expiration time on each request.
- **CORS Configured**: CORS is set up to allow development clients to make asynchronous queries (customizable in `app/main.py`).
