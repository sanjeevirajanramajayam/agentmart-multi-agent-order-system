from datetime import datetime
from database.mongodb import db



def create_order(products, address):

    order = {
        "products": products,
        "address": address,
        "status": "pending",
        "created_at": datetime.now(),
    }

    result = db.orders.insert_one(order)

    return str(result.inserted_id)
