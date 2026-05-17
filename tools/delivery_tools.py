from bson.objectid import ObjectId
from database.mongodb import db



def update_delivery_status(order_id: str, status: str):

    result = db.orders.update_one(
        {"_id": ObjectId(order_id)},
        {"$set": {"status": status}},
    )

    return result.modified_count > 0
