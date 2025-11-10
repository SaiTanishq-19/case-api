from .db import get_session

def db_session_dep():
    yield from get_session()
