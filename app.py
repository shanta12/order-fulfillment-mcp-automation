import streamlit as st
from database.db_operations import get_new_orders, update_order_status
from browser.shipping_portal import open_shipping_portal
from services.label_service import create_label
from services.email_service import send_email

st.set_page_config(page_title="Order Fulfillment Automation")

st.title("📦 End-to-End Order Fulfillment System")
st.write("Click below to process pending orders.")

if st.button("🚀 Process Orders"):

    orders = get_new_orders()

    # Show columns for debugging (you can remove later)
    st.write("Detected Columns:", list(orders.columns))

    if orders.empty:
        st.success("No new orders found.")
    else:
        st.info(f"Found {len(orders)} new order(s). Processing...")

        # Open shipping portal once
        open_shipping_portal()

        # Detect address column automatically
        address_column = None
        for col in orders.columns:
            if "address" in col.lower() or "location" in col.lower():
                address_column = col
                break

        for index, order in orders.iterrows():

            order_id = order["id"]
            customer_name = order["customer_name"]
            email = order["email"]
            product = order["product"]

            # Use detected address column
            address = order[address_column] if address_column else "Address Not Available"

            st.write(f"Processing Order ID: {order_id}")

            # Create shipping label
            label_file = create_label(order_id, customer_name, product, address)
            st.success(f"Label Created: {label_file}")

            # Simulated Email
            send_email(email, "TRK123456")
            st.success(f"Tracking details sent to {email}")

            # Update order status
            update_order_status(order_id, "SHIPPED")

        st.success("🎉 All orders processed successfully!")