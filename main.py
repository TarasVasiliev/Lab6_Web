from fastapi import FastAPI, HTTPException
from typing import Dict, List
from models import Order, OrderInDB

app = FastAPI()

# --- ІМІТАЦІЯ БАЗИ ДАНИХ (для тестування) ---
# orders_db: словник, де ключ — це ID, а значення — об'єкт OrderInDB
orders_db: Dict[int, OrderInDB] = {}
next_order_id = 1

# --- РОУТИ API ---

# 1. READ ALL (Отримати всі замовлення)
@app.get("/orders", response_model=List[OrderInDB], tags=["Orders"])
def get_all_orders():
    """Повертає список усіх замовлень."""
    return list(orders_db.values())

# 2. READ ONE (Отримати замовлення за ID)
@app.get("/orders/{order_id}", response_model=OrderInDB, tags=["Orders"])
def get_order_by_id(order_id: int):
    """Повертає одне замовлення за його ID."""
    if order_id not in orders_db:
        raise HTTPException(status_code=404, detail="Order not found")
    return orders_db[order_id]

# 3. CREATE (Створити нове замовлення)
@app.post("/orders", response_model=OrderInDB, status_code=201, tags=["Orders"])
def create_order(order: Order):
    """Створює нове замовлення."""
    global next_order_id
    new_order = OrderInDB(id=next_order_id, **order.dict())
    orders_db[next_order_id] = new_order
    next_order_id += 1
    return new_order

# 4. UPDATE (Оновити замовлення)
@app.put("/orders/{order_id}", response_model=OrderInDB, tags=["Orders"])
def update_order(order_id: int, updated_data: Order):
    """Оновлює існуюче замовлення за ID."""
    if order_id not in orders_db:
        raise HTTPException(status_code=404, detail="Order not found")
    
    # Створюємо новий об'єкт OrderInDB, зберігаючи старий ID
    current_order = orders_db[order_id].dict()
    update_data = updated_data.dict(exclude_unset=True) # Оновлюємо тільки передані поля
    
    updated_order = OrderInDB(id=order_id, **current_order, **update_data)
    orders_db[order_id] = updated_order
    return updated_order

# 5. DELETE (Видалити замовлення)
@app.delete("/orders/{order_id}", tags=["Orders"])
def delete_order(order_id: int):
    """Видаляє замовлення за ID."""
    if order_id not in orders_db:
        raise HTTPException(status_code=404, detail="Order not found")
    
    del orders_db[order_id]
    return {"message": "Order deleted successfully"}