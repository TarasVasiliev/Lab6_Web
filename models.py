from pydantic import BaseModel
from typing import Optional

# 1. Схема для вхідних даних (при створенні/редагуванні)
class Order(BaseModel):
    employee_surname: str
    order_sum: float
    product_name: str
    client_company: str
    customer_surname: str

# 2. Схема для даних, що зберігаються/повертаються (додаємо ID)
class OrderInDB(Order):
    id: int