import os

def create_label(order_id, customer_name, product, address):

    folder = "shipping_labels"
    os.makedirs(folder, exist_ok=True)

    file_path = f"{folder}/label_{order_id}.txt"

    with open(file_path, "w") as file:
        file.write("===== SHIPPING LABEL =====\n")
        file.write(f"Order ID: {order_id}\n")
        file.write(f"Customer: {customer_name}\n")
        file.write(f"Product: {product}\n")
        file.write(f"Address: {address}\n")
        file.write("==========================\n")

    return file_path