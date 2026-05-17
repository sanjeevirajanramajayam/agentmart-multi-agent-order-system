from fastapi import FastAPI
from pydantic import BaseModel
from database.mongodb import db
from agents.orchestrator.agent import root_agent

app = FastAPI(title="AgentMart")

class OrderRequest(BaseModel):
    products: list
    address: str

def serialize_doc(doc):
    if doc and "_id" in doc:
        doc["_id"] = str(doc["_id"])
    return doc

@app.get("/")
def home():
    return {"message": "AgentMart AI System Running"}

@app.post("/seed")
def seed_database():
    db.products.delete_many({})
    db.orders.delete_many({})
    sample_products = [
        {"_id": "prod1", "name": "Laptop", "price": 999.99, "quantity": 10},
        {"_id": "prod2", "name": "Smartphone", "price": 599.99, "quantity": 15},
        {"_id": "prod3", "name": "Headphones", "price": 99.99, "quantity": 30}
    ]
    db.products.insert_many(sample_products)
    return {"message": "Sample products added successfully!", "products": sample_products}

@app.get("/inventory")
def get_inventory():
    products = list(db.products.find({}))
    return [serialize_doc(p) for p in products]

@app.get("/orders")
def get_orders():
    orders = list(db.orders.find({}))
    return [serialize_doc(o) for o in orders]

@app.post("/process-order")
def process_order(order: OrderRequest):
    prompt = (
        f"Process the following order:\n"
        f"Products: {order.products}\n"
        f"Delivery Address: {order.address}\n\n"
        f"Ensure you validate stock, create the order, and set delivery status to in_transit."
    )
    
    from google.adk import Runner
    from google.adk.sessions import InMemorySessionService
    from google.genai import types
    
    runner = Runner(
        app_name="AgentMart",
        agent=root_agent,
        session_service=InMemorySessionService(),
        auto_create_session=True
    )
    
    msg = types.Content(role='user', parts=[types.Part.from_text(text=prompt)])
    events = runner.run(user_id="demo", session_id="demo", new_message=msg)
    
    responses = []
    for e in events:
        if getattr(e, "content", None) and getattr(e.content, "parts", None):
            responses.append(e.content.parts[0].text)
            
    final_response = "\n".join(responses) if responses else "Agents completed execution."
    
    return {
        "status": "success",
        "message": "Order processing complete",
        "order_details": order.dict(),
        "ai_response": final_response
    }
