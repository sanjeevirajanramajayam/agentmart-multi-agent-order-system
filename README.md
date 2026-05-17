# AgentMart

AgentMart is a multi-agent AI order management system built with Google ADK, Gemini, FastAPI, and MongoDB.

## Project Analysis (Current State)

This repository currently provides:

- A **FastAPI backend** (`api/main.py`) with endpoints for seeding data, listing inventory/orders, and triggering AI order processing.
- A **Google ADK multi-agent workflow** (`agents/`) using:
  - `inventory_agent` for stock checks/updates
  - `order_agent` for order creation
  - `delivery_agent` for delivery status updates
  - `judge_agent` for workflow quality evaluation
  - An orchestrator pipeline (`SequentialAgent` + `LoopAgent`) to run them in sequence.
- A **MongoDB persistence layer** (`database/mongodb.py`) with `products` and `orders` collections.
- A **Streamlit dashboard** (`ui.py`) for inventory view, order placement, and admin seeding actions.

## Tech Stack

- Python
- Google ADK
- Gemini (`gemini-2.0-flash`)
- FastAPI + Uvicorn
- MongoDB (Atlas/local)
- Streamlit

## Repository Structure

```text
api/                    # FastAPI app and endpoints
agents/
  inventory/            # Inventory agent
  orders/               # Order agent
  delivery/             # Delivery agent
  judge/                # Judge/evaluator agent
  orchestrator/         # Pipeline orchestration
database/               # MongoDB client setup
tools/                  # Agent tool functions (db operations)
ui.py                   # Streamlit dashboard
requirements.txt        # Python dependencies
```

## Setup

### 1) Clone and install dependencies

```bash
pip install -r requirements.txt
```

### 2) Configure environment variables

Create a `.env` file in the project root:

```env
MONGODB_URI=your_mongodb_connection_string
```

## Running the Project

### Run FastAPI backend

```bash
uvicorn api.main:app --reload
```

API will be available at:

- `http://127.0.0.1:8000`
- Swagger docs: `http://127.0.0.1:8000/docs`

### Run Streamlit UI

In a second terminal:

```bash
streamlit run ui.py
```

## API Endpoints

- `GET /` — Health message
- `POST /seed` — Clears and seeds sample products/orders
- `GET /inventory` — List products
- `GET /orders` — List orders
- `POST /process-order` — Runs ADK multi-agent order workflow

### Example `POST /process-order` payload

```json
{
  "products": [
    { "product_id": "prod1", "quantity": 1 }
  ],
  "address": "123 AI Street"
}
```

## Agent Workflow Summary

1. Inventory agent validates and updates stock.
2. Order agent creates order records.
3. Delivery agent updates delivery/order status.
4. Judge agent evaluates workflow quality.
5. Orchestrator loops workflow (up to 2 iterations) for validation.

## Notes

- MongoDB connectivity depends on `MONGODB_URI`.
- `/seed` deletes existing `products` and `orders` before inserting sample products.
- The process-order runtime uses in-memory ADK session service.
