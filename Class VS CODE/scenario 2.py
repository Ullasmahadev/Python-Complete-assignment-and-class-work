import math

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

restaurant = (6, 7)

# Find available partners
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


available.sort(
    key=lambda p: (
        p["distance"],
        p["deliveries"],
        -p["rating"],
        -p["idle"]
    )
)


if len(available) == 0:

    print("All delivery partners are busy.")
    print("Order placed in waiting queue.")

else:

    selected = available[0]

    # Update partner details
    selected["status"] = 0
    selected["deliveries"] += 1

    print("Delivery Assigned to", selected["id"])

    print("\nUpdated Partner Details:")
    print("-------------------------")
    print("Partner ID       :", selected["id"])
    print("Name             :", selected["name"])
    print("Location         :", selected["location"])
    print("Status           : Busy")
    print("Deliveries Today :", selected["deliveries"])
    print("Rating           :", selected["rating"])
    print("Distance         :", round(selected["distance"], 2))