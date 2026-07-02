"""  
Phần I: Báo cáo phân tích

    Input: product_id (int), quantity (int).

    Các bước xử lý: 
        (1) Tìm kiếm sản phẩm bằng ID 
        -> (2) Validate logic số lượng (tồn kho, >0) 
        -> (3) Trừ kho 
        -> (4) Lưu đơn hàng 
        -> (5) Trả về kết quả 201.
"""

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field


app = FastAPI()

class OrderRequestDTO(BaseModel):
    product_id : int
    quantity : int = Field(gt= 0)

products_db = [
    {"id": 101, "name": "Bàn phím cơ", "stock": 5, "price": 1200000.0},
    {"id": 102, "name": "Chuột Gaming", "stock": 2, "price": 600000.0}
]
orders_db = []


@app.get("/orders", tags= ["Orders"])
def get_all_order():
    return {
        "statusCode": status.HTTP_200_OK,
        "message": "Lấy đơn hàng thành công!",
        "data": orders_db
    }

@app.post("/orders", tags= ["Orders"])
def create_order(order : OrderRequestDTO):
    if not products_db:
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND,
            detail= "Không có dữ liệu"
        )

    for item in products_db:
        if order.product_id == item.get("id"):
            if order.quantity > item.get("stock"):
                raise HTTPException(
                    status_code= status.HTTP_400_BAD_REQUEST,
                    detail= "Số lượng tồn kho không đủ để giao dịch!"
                )
            new_order = {
                "order_id": len(orders_db) + 1,
                "name": item.get("name"),
                "stock": order.qly,
                "price": item.get("price") * order.quantity
            }
            orders_db.append(new_order)
            item["stock"] -= order.quantity
            return {
                "statusCode": status.HTTP_201_CREATED,
                "message": "Thêm đơn hàng thành công!"
            }
            
    else:
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND,
            detail= "Không tìm thấy dữ liệu"
        )