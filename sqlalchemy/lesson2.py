from sqlalchemy import create_engine, text

engine = create_engine(
    "postgresql+psycopg://store:store_dev@localhost:5434/store",
    echo=True,
)

with engine.connect() as conn:
    conn.execute(text("DROP TABLE IF EXISTS products"))
    conn.execute(text("""
        CREATE TABLE products (
            id serial PRIMARY KEY,
            name text NOT NULL,
            price_naira numeric(10, 2) NOT NULL,
            stock INTEGER NOT NULL
        )
    """))
    conn.commit()

with engine.connect() as conn:
    conn.execute(text("""
        INSERT INTO products (name, price_naira, stock)
        VALUES ('Oraimo 20000mAh power bank', 18750.00, 37)
    """))
    conn.commit()
    count = conn.execute(text("SELECT COUNT(*) FROM products")).scalar_one()
    print("inside:", count)

with engine.connect() as conn:
    count = conn.execute(text("SELECT COUNT(*) FROM products")).scalar_one()
    print("after:", count)
