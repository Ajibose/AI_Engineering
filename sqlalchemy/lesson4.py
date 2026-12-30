from sqlalchemy import create_engine, text

engine = create_engine(
    "postgresql+psycopg://store:store_dev@localhost:5434/store",
    echo=True,
)

with engine.begin() as conn:
    conn.execute(text("DELETE FROM orders"))
    conn.execute(text("""
        INSERT INTO orders (product_id, quantity, customer_phone)
        VALUES (1, 1, '08031234567'), (1, 2, '07065550192'), (1, 1, '09021187463')
    """))

def find_unsafe(conn, phone):
    sql = f"SELECT id, customer_phone FROM orders WHERE customer_phone = '{phone}'"
    return conn.execute(text(sql)).all()

def find_safe(conn, phone):
    sql = "SELECT id, customer_phone FROM orders WHERE customer_phone = :phone"
    return conn.execute(text(sql), {"phone": phone}).all()

typed_by_user = "' OR '1'='1"

with engine.connect() as conn:
    print("unsafe:", find_unsafe(conn, typed_by_user))
    print("safe:", find_safe(conn,typed_by_user))