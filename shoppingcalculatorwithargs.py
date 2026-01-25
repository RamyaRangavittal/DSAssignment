def calculate_bill(*args,tax=0.05,discount=0):
    itemcost= args[0]
    quantity= args[1]

    total= (itemcost*quantity)+(itemcost*quantity*tax)-discount
    return total

#positional
print("Bill 1 -", calculate_bill(500,2))

# with  custom tax
print("Bill 2 -", calculate_bill(500,2,tax=0.1))

# with custom discount

print("Bill 3 -", calculate_bill(500,2,discount=0.1))

# with custom tax and discount
print("Bill 4 -", calculate_bill(500,2,tax=0.08,discount=100))