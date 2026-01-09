x = 5
y = 5
print(x == y)
print(x is y)

lin = ["a", "b", 1, [2,4], {'a':6,'b':['abc', 'def']}]
#output: abcabdef7
lin[4][b][0] + lin[0] + lin[4][b][1] + str(lin[4]['a']) + lin[2]

Data = [10, "hello", [5,3], {"x": 2, "y": "world"}]
# !hello world 8


mystery = [
    [["deep"], {"key": "value"}],
    "middle",
    {"outer": {"inner": 100}},
    [5, [10, 15]]
]
# !deepmiddlevalue130
mystery[0][0][0] + mystery[1] + mystery[0][1]['key'] \
+ str(mystery[2]["outer"]["inner"])


def read_positive_number(prompt, cast=float):
    while True:
        try:
            v = cast(input(prompt).strip())
            if v < 0:
                print("Please enter a non-negative value.")
                continue
            return v
        except ValueError:
            print("Invalid input. Try again.")


def main():
    print("Restaurant Bill Calculator")
    n = int(read_positive_number("Enter number of distinct items: ", int))
    items = []
    for i in range(1, n + 1):
        name = input(f"Item {i} name: ").strip()
        price = read_positive_number(f"Item {i} price: ")
        qty = read_positive_number(f"Item {i} quantity: ", int)
        items.append((name, price, qty))

    tip_percent = read_positive_number("Enter tip percentage (e.g. 10 for 10%): ")

    subtotal = sum(price * qty for _, price, qty in items)
    tax_rate = 0.05
    tax = subtotal * tax_rate
    tip = (subtotal + tax) * (tip_percent / 100)
    grand_total = subtotal + tax + tip

    print("\n--- BILL ---")
    for name, price, qty in items:
        line_total = price * qty
        print(f"{name}: {price:.2f} x {qty} = {line_total:.2f}")

    print(f"Subtotal: {subtotal:.2f}")
    print(f"Tax (5%): {tax:.2f}")
    print(f"Tip ({tip_percent:.0f}%): {tip:.2f}")
    print(f"TOTAL: {grand_total:.2f}")


if _name_ == '_main_':
    main()