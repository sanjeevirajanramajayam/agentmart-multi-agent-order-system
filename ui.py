import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="AgentMart Dashboard", layout="wide", page_icon="🤖")

st.title("🤖 AgentMart Dashboard")
st.markdown("Multi-Agent AI Order Management System")

# Sidebar
st.sidebar.header("Navigation")
page = st.sidebar.radio("Go to", ["Dashboard", "Place Order", "Admin Settings"])

if page == "Dashboard":
    st.header("📦 Current Inventory")
    try:
        inv_res = requests.get(f"{API_URL}/inventory")
        if inv_res.status_code == 200:
            inventory = inv_res.json()
            if inventory:
                st.table(inventory)
            else:
                st.info("No products in inventory.")
    except Exception as e:
        st.error(f"Error fetching inventory: {e}")

    st.header("🚚 Recent Orders")
    try:
        ord_res = requests.get(f"{API_URL}/orders")
        if ord_res.status_code == 200:
            orders = ord_res.json()
            if orders:
                st.table(orders)
            else:
                st.info("No orders found.")
    except Exception as e:
        st.error(f"Error fetching orders: {e}")

elif page == "Place Order":
    st.header("🛒 Place New Order")
    
    st.markdown("Available Products for Reference:")
    try:
        inv_res = requests.get(f"{API_URL}/inventory")
        if inv_res.status_code == 200:
            for item in inv_res.json():
                st.write(f"- **{item['name']}** (ID: `{item['_id']}`) - Stock: {item['quantity']}")
    except:
        pass
        
    st.markdown("---")
    
    with st.form("order_form"):
        prod_id = st.text_input("Product ID (e.g. prod1)")
        quantity = st.number_input("Quantity", min_value=1, value=1)
        address = st.text_input("Delivery Address", value="123 AI Street")
        
        submit = st.form_submit_button("Submit Order to AI Agents", type="primary")
        
        if submit:
            if not prod_id:
                st.warning("Please enter a product ID")
            else:
                with st.spinner("🤖 AI Agents are processing your order..."):
                    payload = {
                        "products": [{"product_id": prod_id, "quantity": quantity}],
                        "address": address
                    }
                    try:
                        res = requests.post(f"{API_URL}/process-order", json=payload)
                        if res.status_code == 200:
                            st.success("Order Processed Successfully!")
                            data = res.json()
                            
                            # Render the AI response nicely!
                            if "ai_response" in data and data["ai_response"]:
                                st.markdown("### 🤖 AI Agent Response")
                                st.markdown(data["ai_response"])
                            
                            with st.expander("Raw System Output"):
                                st.json(data)
                        else:
                            st.error(f"Error: {res.text}")
                    except Exception as e:
                        st.error(f"Connection Error: {e}")

elif page == "Admin Settings":
    st.header("⚙️ Admin Controls")
    
    st.warning("Warning: Seeding the database will delete existing products and orders.")
    if st.button("Seed Dummy Database"):
        try:
            res = requests.post(f"{API_URL}/seed")
            if res.status_code == 200:
                st.success("Database seeded with sample products successfully!")
                st.json(res.json())
            else:
                st.error("Failed to seed database.")
        except Exception as e:
            st.error(f"Connection Error: {e}")
