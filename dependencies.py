from db import SessionLocal


def get_db():
    """
    FastAPI dependency: provides a database session per request.
    - Opens a session when the endpoint is called
    - Closes it automatically when the response is sent
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
