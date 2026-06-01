print("*** Welcome to Tabs Delight ***")
print("===============================")
print("Your satisfaction is our delight")
print("===============================")

first_name = "Jason"
last_name = "Jacobs"

item1Name = "Notebook"
item1Price = 20.5
item1Qty = 3

item1Total = item1Price * item1Qty

item2Name = "Pen pack"
item2Price = 1.75
item2Qty = 2

item2Total = item2Price * item2Qty

subtotal = item1Total + item2Total
tax_rate = 0.06
tax = subtotal * tax_rate
total = subtotal + tax

amount_paid = 80.0
change_due = amount_paid - total

print(f"Customer: {first_name} {last_name}")
print(f"{item1Name}: {item1Qty} x ${item1Price:.2f} = ${item1Total:.2f}")
print(f"{item2Name}: {item2Qty} x ${item2Price:.2f} = ${item2Total:.2f}")
print(f"Subtotal: ${subtotal:.2f}")
print(f"Tax: ${tax:.2f}")
print(f"Total: ${total:.2f}")
print(f"Paid: ${amount_paid:.2f}")
print(f"Change due: ${change_due:.2f}")