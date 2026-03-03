from database.db_operations import get_new_orders, update_order_status
from services.label_service import generate_label
from services.email_service import send_email
from browser.shipping_portal import open_shipping_portal

def process_orders():

    orders = get_new_orders()

    if orders.empty:
        print("No new orders found.")
        return

    # Simulate browser login
    open_shipping_portal()

    for index, row in orders.iterrows():

        order_id = row["id"]
        name = row["customer_name"]
        email = row["email"]
        product = row["product"]

        print(f"Processing Order {order_id}")

        # Generate label
        generate_label(order_id, name, product)

        # Send email
        send_email(email, "TRK123456")

        # Update DB
        update_order_status(order_id)

    print("All orders processed.")

if __name__ == "__main__":
    process_orders()