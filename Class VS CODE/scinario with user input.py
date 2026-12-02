import math

# -------------------------------
# ORDER DETAILS
# -------------------------------

print("========== ONLINE FOOD DELIVERY SYSTEM ==========")

order_id = input("Enter Order ID: ")
customer_name = input("Enter Customer Name: ")
food_item = input("Enter Food Item: ")

restaurant_x = int(input("Enter Restaurant X coordinate: "))
restaurant_y = int(input("Enter Restaurant Y coordinate: "))

restaurant = (restaurant_x, restaurant_y)

print("\n========== ORDER DETAILS ==========")
print("Order ID       :", order_id)
print("Customer Name  :", customer_name)
print("Food Item      :", food_item)
print("Restaurant     :", restaurant)


# -------------------------------
# DELIVERY PARTNER DETAILS
# -------------------------------

partners = [
    {
        "id": "D101",
        "name": "Rahul",
        "location": (12, 11),
        "status": 1,
        "deliveries": 8,
        "rating": 5,
        "idle": 10
    },
    {
        "id": "D102",
        "name": "Anu",
        "location": (9, 8),
        "status": 1,
        "deliveries": 4,
        "rating": 4,
        "idle": 15
    },
    {
        "id": "D103",
        "name": "Kiran",
        "location": (9, 8),
        "status": 0,
        "deliveries": 4,
        "rating": 3,
        "idle": 20
    },
    {
        "id": "D104",
        "name": "John",
        "location": (11, 9),
        "status": 1,
        "deliveries": 2,
        "rating": 5,
        "idle": 8
    }
]


# -------------------------------
# FIND AVAILABLE PARTNERS
# -------------------------------

available = []

for partner in partners:

    if partner["status"] == 1:

        x1, y1 = partner["location"]
        x2, y2 = restaurant

        distance = math.sqrt(
            (x1 - x2) ** 2 +
            (y1 - y2) ** 2
        )

        partner["distance"] = distance
        available.append(partner)


# -------------------------------
# SELECT DELIVERY PARTNER
# -------------------------------

available.sort(
    key=lambda p: (
        p["distance"],
        p["deliveries"],
        -p["rating"],
        -p["idle"]
    )
)


# -------------------------------
# ASSIGN DELIVERY
# -------------------------------

if len(available) == 0:

    print("\nAll delivery partners are busy.")
    print("Order placed in waiting queue.")

else:

    selected = available[0]

    # Update partner information
    selected["status"] = 0
    selected["deliveries"] += 1

    print("\n========== DELIVERY ASSIGNMENT ==========")
    print("Delivery Assigned to:", selected["id"])

    print("\n========== UPDATED PARTNER DETAILS ==========")
    print("---------------------------------------------")
    print("Partner ID       :", selected["id"])
    print("Name             :", selected["name"])
    print("Location         :", selected["location"])
    print("Status           : Busy")
    print("Deliveries Today :", selected["deliveries"])
    print("Rating           :", selected["rating"])
    print("Distance         :", round(selected["distance"], 2))

    print("\n========== FINAL ORDER STATUS ==========")
    print("Order ID         :", order_id)
    print("Customer Name    :", customer_name)
    print("Food Item        :", food_item)
    print("Assigned Partner :", selected["id"])
    print("Order Status     : Confirmed")