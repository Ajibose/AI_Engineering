from sqlalchemy import create_engine, text

engine = create_engine(
    "postgresql+psycopg://store:store_dev@localhost:5434/store",
    echo=True
)

print("engine_created")

with engine.connect() as conn:
    pid = conn.execute(text("SELECT pg_backend_pid()")).scalar_one()
    print("First:", pid)

with engine.connect() as conn:
    pid = conn.execute(text("SELECT pg_backend_pid()")).scalar_one()
    print("First:", pid)