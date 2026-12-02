def calculate_bill(category, units):
    category = category.lower()

    if category == "domestic":
        rate = 5
    elif category == "commercial":
        rate = 8
    elif category == "heavy load":
        rate = 12
    else:
        print("Invalid consumer category")
        return

    if units <= 120:
        bill = 0
    else:
        bill = (units - 120) * rate

    return bill
category = input("Enter consumer category (Domestic/Commercial/Heavy Load): ")
units = int(input("Enter units consumed: "))
bill = calculate_bill(category, units)
if bill is not None:
    print("\nConsumer Category:", category)
    print("Units Consumed:", units)
    print("Total Electricity Bill: Rs.", bill)