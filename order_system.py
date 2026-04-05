import copy
import collections

menu = {
    "Paneer Tikka":   {"category": "Starters",  "price": 180.0, "available": True},
    "Chicken Wings":  {"category": "Starters",  "price": 220.0, "available": False},
    "Veg Soup":       {"category": "Starters",  "price": 120.0, "available": True},
    "Butter Chicken": {"category": "Mains",     "price": 320.0, "available": True},
    "Dal Tadka":      {"category": "Mains",     "price": 180.0, "available": True},
    "Veg Biryani":    {"category": "Mains",     "price": 250.0, "available": True},
    "Garlic Naan":    {"category": "Mains",     "price":  40.0, "available": True},
    "Gulab Jamun":    {"category": "Desserts",  "price":  90.0, "available": True},
    "Rasgulla":       {"category": "Desserts",  "price":  80.0, "available": True},
    "Ice Cream":      {"category": "Desserts",  "price": 110.0, "available": False},
}

inventory = {
    "Paneer Tikka":   {"stock": 10, "reorder_level": 3},
    "Chicken Wings":  {"stock":  8, "reorder_level": 2},
    "Veg Soup":       {"stock": 15, "reorder_level": 5},
    "Butter Chicken": {"stock": 12, "reorder_level": 4},
    "Dal Tadka":      {"stock": 20, "reorder_level": 5},
    "Veg Biryani":    {"stock":  6, "reorder_level": 3},
    "Garlic Naan":    {"stock": 30, "reorder_level": 10},
    "Gulab Jamun":    {"stock":  5, "reorder_level": 2},
    "Rasgulla":       {"stock":  4, "reorder_level": 3},
    "Ice Cream":      {"stock":  7, "reorder_level": 4},
}

sales_log = {
    "2025-01-01": [
        {"order_id": 1,  "items": ["Paneer Tikka", "Garlic Naan"],          "total": 220.0},
        {"order_id": 2,  "items": ["Gulab Jamun", "Veg Soup"],              "total": 210.0},
        {"order_id": 3,  "items": ["Butter Chicken", "Garlic Naan"],        "total": 360.0},
    ],
    "2025-01-02": [
        {"order_id": 4,  "items": ["Dal Tadka", "Garlic Naan"],             "total": 220.0},
        {"order_id": 5,  "items": ["Veg Biryani", "Gulab Jamun"],           "total": 340.0},
    ],
    "2025-01-03": [
        {"order_id": 6,  "items": ["Paneer Tikka", "Rasgulla"],             "total": 260.0},
        {"order_id": 7,  "items": ["Butter Chicken", "Veg Biryani"],        "total": 570.0},
        {"order_id": 8,  "items": ["Garlic Naan", "Gulab Jamun"],           "total": 130.0},
    ],
    "2025-01-04": [
        {"order_id": 9,  "items": ["Dal Tadka", "Garlic Naan", "Rasgulla"], "total": 300.0},
        {"order_id": 10, "items": ["Paneer Tikka", "Gulab Jamun"],          "total": 270.0},
    ],
}

# ===== MENU DISPLAY BY CATEGORY =====
print("===== RESTAURANT MENU =====\n")

# Get unique categories in order
categories = []
for item in menu.values():
    if item["category"] not in categories:
        categories.append(item["category"])

# Print menu grouped by category
for category in categories:
    print(f"===== {category} =====")
    for item_name, item_info in menu.items():
        if item_info["category"] == category:
            price_str = f"₹{item_info['price']:.2f}"
            availability = "[Available]" if item_info["available"] else "[Unavailable]"
            print(f"{item_name:<20} {price_str:>10}   {availability}")
    print()

# ===== MENU STATISTICS =====
print("===== MENU STATISTICS =====\n")

# Total number of items
total_items = len(menu)
print(f"Total number of items on the menu: {total_items}")

# Total number of available items
available_count = sum(1 for item in menu.values() if item["available"])
print(f"Total number of available items: {available_count}")

# ===== ORDER SIMULATION =====
cart = []

def add_to_cart(item_name, quantity):
    if item_name not in menu:
        print(f"Error: {item_name} does not exist in the menu.")
        return
    if not menu[item_name]["available"]:
        print(f"Error: {item_name} is currently unavailable.")
        return
    # Check if already in cart
    for cart_item in cart:
        if cart_item["item"] == item_name:
            cart_item["quantity"] += quantity
            print(f"Updated {item_name} quantity to {cart_item['quantity']}")
            return
    # Add new entry
    price = menu[item_name]["price"]
    cart.append({"item": item_name, "quantity": quantity, "price": price})
    print(f"Added {item_name} x{quantity} to cart")

def remove_from_cart(item_name):
    for i, cart_item in enumerate(cart):
        if cart_item["item"] == item_name:
            cart.pop(i)
            print(f"Removed {item_name} from cart")
            return
    print(f"Error: {item_name} is not in the cart.")

def update_quantity(item_name, new_quantity):
    for cart_item in cart:
        if cart_item["item"] == item_name:
            cart_item["quantity"] = new_quantity
            print(f"Updated {item_name} quantity to {new_quantity}")
            return
    print(f"Error: {item_name} is not in the cart.")

# Simulate the sequence
print("\n===== ORDER SIMULATION =====\n")

add_to_cart("Paneer Tikka", 2)
print("Cart:", cart)

add_to_cart("Gulab Jamun", 1)
print("Cart:", cart)

add_to_cart("Paneer Tikka", 1)
print("Cart:", cart)

add_to_cart("Mystery Burger", 1)
print("Cart:", cart)

add_to_cart("Chicken Wings", 1)
print("Cart:", cart)

remove_from_cart("Gulab Jamun")
print("Cart:", cart)

# Print Order Summary
print("\n========== Order Summary ==========")
subtotal = 0
for item in cart:
    item_total = item["quantity"] * item["price"]
    subtotal += item_total
    print(f"{item['item']:<20} x{item['quantity']:<2}    ₹{item_total:>7.2f}")

print("------------------------------------")
gst = subtotal * 0.05
total = subtotal + gst
print(f"Subtotal:                ₹{subtotal:>7.2f}")
print(f"GST (5%):                ₹{gst:>7.2f}")
print(f"Total Payable:           ₹{total:>7.2f}")
print("====================================")

# Most expensive item
most_expensive = max(menu.items(), key=lambda x: x[1]["price"])
print(f"Most expensive item: {most_expensive[0]} (₹{most_expensive[1]['price']:.2f})")

# Items priced under ₹150
print(f"\nItems priced under ₹150:")
budget_items = [(name, info["price"]) for name, info in menu.items() if info["price"] < 150]
for item_name, price in budget_items:
    print(f"  {item_name:<20} ₹{price:.2f}")

# ===== INVENTORY MANAGEMENT =====
inventory_backup = copy.deepcopy(inventory)

print("\n===== INVENTORY BACKUP DEMONSTRATION =====")
print("Original inventory Paneer Tikka stock:", inventory["Paneer Tikka"]["stock"])

# Manually change one stock value
inventory["Paneer Tikka"]["stock"] = 999
print("After manual change - inventory:", inventory["Paneer Tikka"]["stock"])
print("Backup (unaffected):", inventory_backup["Paneer Tikka"]["stock"])

# Restore inventory to original state
inventory = copy.deepcopy(inventory_backup)
print("Restored inventory:", inventory["Paneer Tikka"]["stock"])

# Simulate order fulfillment
print("\n===== ORDER FULFILLMENT SIMULATION =====")
for cart_item in cart:
    item_name = cart_item["item"]
    quantity_needed = cart_item["quantity"]
    current_stock = inventory[item_name]["stock"]
    if current_stock >= quantity_needed:
        inventory[item_name]["stock"] -= quantity_needed
        print(f"Deducted {quantity_needed} from {item_name}. New stock: {inventory[item_name]['stock']}")
    else:
        deducted = current_stock
        inventory[item_name]["stock"] = 0
        print(f"Warning: Insufficient stock for {item_name}. Deducted {deducted} (only {current_stock} available). Stock now: 0")

# Reorder alerts
print("\n===== REORDER ALERTS =====")
for item_name, item_info in inventory.items():
    if item_info["stock"] <= item_info["reorder_level"]:
        print(f"⚠ Reorder Alert: {item_name} — Only {item_info['stock']} unit(s) left (reorder level: {item_info['reorder_level']})")

# Final comparison
print("\n===== FINAL INVENTORY COMPARISON =====")
print("Current inventory:")
for item, info in inventory.items():
    print(f"  {item}: {info['stock']} units")

print("\nBackup inventory:")
for item, info in inventory_backup.items():
    print(f"  {item}: {info['stock']} units")

# ===== SALES ANALYSIS =====

# Total revenue per day
print("\n===== TOTAL REVENUE PER DAY =====")
for date, orders in sales_log.items():
    daily_total = sum(order["total"] for order in orders)
    print(f"{date}: ₹{daily_total:.2f}")

# Best-selling day
best_day = max(sales_log.items(), key=lambda x: sum(order["total"] for order in x[1]))
print(f"\nBest-selling day: {best_day[0]} (₹{sum(order['total'] for order in best_day[1]):.2f})")

# Most ordered item
item_orders = collections.defaultdict(int)
for orders in sales_log.values():
    for order in orders:
        for item in order["items"]:
            item_orders[item] += 1
most_ordered = max(item_orders.items(), key=lambda x: x[1])
print(f"\nMost ordered item: {most_ordered[0]} (appears in {most_ordered[1]} orders)")

# Add new day
sales_log["2025-01-05"] = [
    {"order_id": 11, "items": ["Butter Chicken", "Gulab Jamun", "Garlic Naan"], "total": 490.0},
    {"order_id": 12, "items": ["Paneer Tikka", "Rasgulla"],                     "total": 260.0},
]

# Reprint revenue per day
print("\n===== UPDATED TOTAL REVENUE PER DAY =====")
for date, orders in sales_log.items():
    daily_total = sum(order["total"] for order in orders)
    print(f"{date}: ₹{daily_total:.2f}")

# Updated best-selling day
best_day = max(sales_log.items(), key=lambda x: sum(order["total"] for order in x[1]))
print(f"\nUpdated best-selling day: {best_day[0]} (₹{sum(order['total'] for order in best_day[1]):.2f})")

# Numbered list of all orders
print("\n===== ALL ORDERS ACROSS ALL DATES =====")
order_number = 1
for date, orders in sales_log.items():
    for order in orders:
        items_str = ", ".join(order["items"])
        print(f"{order_number}. [{date}] Order #{order['order_id']} — ₹{order['total']:.2f} — Items: {items_str}")
        order_number += 1


