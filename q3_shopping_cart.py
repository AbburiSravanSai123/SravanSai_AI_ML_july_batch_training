# q3_shopping_cart.py

# Part A - Spot the Bug

def add_item_bug(item, cart=[]):
    cart.append(item)
    return cart

print("Part A Output:")
print(add_item_bug("apple"))
print(add_item_bug("banana"))
print(add_item_bug("milk", cart=["bread"]))
print(add_item_bug("eggs"))

# Part B - Fix It

def add_item(item, cart=None):
    if cart is None:
        cart = []
    cart.append(item)
    return cart
print("\nPart B Output:")
print(add_item("apple"))
print(add_item("banana"))
print(add_item("eggs"))

# Part C - Shopping Cart

def create_cart(owner, discount=0):
    return {
        "owner": owner,
        "items": [],
        "discount": discount
    }

def add_to_cart(cart, name, price, qty=1):
    item = {
        "name": name,
        "price": price,
        "qty": qty
    }
    cart["items"].append(item)

def update_price(price_tuple, new_price):
    price_tuple[1] = new_price

def calculate_total(cart):
    total = 0
    for item in cart["items"]:
        total += item["price"] * item["qty"]
    discount_amount = total * (cart["discount"] / 100)
    final_total = total - discount_amount
    return final_total

# Demonstration

cart1 = create_cart("Aarav", 10)
cart2 = create_cart("Riya", 5)

add_to_cart(cart1, "Laptop", 50000, 1)
add_to_cart(cart1, "Mouse", 500, 2)

add_to_cart(cart2, "Book", 300, 3)
add_to_cart(cart2, "Pen", 20, 5)

print("\nCustomer 1 Cart:")
print(cart1)

print("\nCustomer 2 Cart:")
print(cart2)

print("\nTotal for Aarav:", calculate_total(cart1))
print("Total for Riya:", calculate_total(cart2))

# Proves carts are independent
add_to_cart(cart1, "Keyboard", 1000, 1)

print("\nAfter modifying Cart 1:")
print("Cart 1:", cart1)
print("Cart 2:", cart2)

# Tuple immutability demonstration
price_info = ("Laptop", 50000)

try:
    update_price(price_info, 55000)
except TypeError as e:
    print("\nTuple Error:")
    print(e)
# Discussion Points

# 1. Why is discount=0 safe but cart=[] dangerous?
# discount=0 is an immutable integer.
# A new value is created when needed.
# cart=[] is mutable.
# The same list object is reused across function calls,
# causing unexpected sharing of data.

# 2. What is the difference between rebinding and mutating?
# Rebinding:
# x = [1, 2]
# x = [3, 4]
# Variable x now refers to a different object.
# Mutating:
# x = [1, 2]
# x.append(3)
# Same object is changed.

# 3. Which are mutable?
#
# Mutable:
# list, dict, set
#
# Immutable:
# tuple, str, int

# 4. When you pass a list into a function and modify it,
# do changes reflect outside?
# Yes.
# Lists are mutable.
# The function receives a reference to the same list object,
# so changes made inside the function are visible outside.