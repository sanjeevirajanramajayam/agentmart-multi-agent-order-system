from database.mongodb import db


def check_stock(product_id: str):
    return db.products.find_one({"_id": product_id})



def update_stock(product_id: str, quantity: int):

    result = db.products.update_one(
        {"_id": product_id},
        {"$inc": {"quantity": -quantity}},
    )

    return result.modified_count > 0
