from sqlalchemy import create_engine
from sqlalchemy.exc import TimeoutError

from tables import DATABASE_URL

engine = create_engine(DATABASE_URL, pool_size=2, max_overflow=0, pool_timeout=3)

first = engine.connect()
second = engine.connect()

try:
    third = engine.connect()
except TimeoutError as error:
    print("Third failed:", error)

first.close()
third = engine.connect()
print("third works now")

second.close()
third.close()