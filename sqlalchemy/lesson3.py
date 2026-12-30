from sqlalchemy import create_engine, text
from sqlalchemy.exc import IntegrityError

engine = create_engine(
    "postgresql+psycopg://store:store_dev@localhost:5434/store",
    echo=True,
)

with engine.begin() as conn:
    conn.execute(text("DROP TABLE IF EXISTS orders"))
    conn.execute(text("DROP TABLE IF EXISTS products"))
    conn.execute(text("""
        CREATE TABLE products (
            id serial PRIMARY KEY,
            name text NOT NULL,
            price_naira numeric(10, 2) NOT NULL,
            stock integer NOT NULL
        )
    """))
    conn.execute(text("""
        CREATE TABLE orders (
            id serial PRIMARY KEY,
            product_id integer NOT NULL REFERENCES products (id),
            quantity integer NOT NULL,
            customer_phone text NOT NULL
        )
    """))

    conn.execute(text("""
        INSERT INTO products (name, price_naira, stock)
        VALUES ('Oraimo 20000mAh power bank', 18750.00, 37)
    """))

try:
    with engine.begin() as conn:
        conn.execute(text("UPDATE products SET stock = stock - 1 WHERE id = 1"))
        conn.execute(text("""
            INSERT INTO orders (product_id, quantity, customer_phone)
            VALUES (1, 1, NULL)
        """))
except IntegrityError as error:
    print("order failed:", error.orig)
    
with engine.connect() as conn:
    stock = conn.execute(text("SELECT stock FROM products WHERE id = 1")).scalar_one()
    orders = conn.execute(text("SELECT count(*) FROM orders")).scalar_one()
    print("stock:", stock, "orders:", orders)