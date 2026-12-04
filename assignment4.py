stock = {
    "tomato": 10,
    "cucumber": 8,
    "melon": 12,
    "eggplant": 6
}

sold = {}
accepted = 0
rejected = 0

def read_amount(text):
    text = text.strip()
    if not text.isdigit():
        raise ValueError("amount must be a whole number")
    amount = int(text)
    if amount < 1 or amount > 15:
        raise ValueError("amount must be from 1 to 15")
    return amount


def sell(stock, plant, amount):
    left = stock[plant]
    if amount > left:
        raise ValueError(f"only {left} left")
    stock[plant] = stock[plant] - amount


def handle_line(stock, line):
    if line.count(":") != 1:
        raise ValueError("use the format 'plant: amount'")
    parts = line.split(":")
    plant = parts[0].strip().lower()
    amount_text = parts[1]
    amount = read_amount(amount_text)
    sell(stock, plant, amount)
    return (plant, amount)

while True:
    line = input("Enter a sale: ")
    if line.strip().lower() == "done":
        break
    try:
        sale_record = handle_line(stock, line)
        plant = sale_record[0]
        amount = sale_record[1]
        sold[plant] = sold.get(plant, 0) + amount
        accepted = accepted + 1
        print(f"{line} -> sold")
    except ValueError as error:
        rejected = rejected + 1
        print(f"{line} -> {error}")
    except KeyError as error:
        rejected = rejected + 1
        print(f"{line} -> unknown plant {error}")

print(f"Accepted: {accepted}")
print(f"Rejected: {rejected}")

if len(sold) == 0:
    print("Sold: none")
else:
    print("Sold:")
    for plant, amount in sold.items():
        print(f"{plant}: {amount}")

    best_plant = ""
    best_amount = 0

    for plant, amount in sold.items():
        if amount > best_amount:
            best_amount = amount
            best_plant = plant

    print(f"Best seller: {best_plant}")


out_of_stock = []

for plant, amount in stock.items():
    if amount == 0:
        out_of_stock.append(plant)
if len(out_of_stock) == 0:
    print("Out of stock: none")
else:
    print(f"Out of stock: {', '.join(out_of_stock)}")
