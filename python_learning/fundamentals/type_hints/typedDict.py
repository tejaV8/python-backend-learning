from typing import TypedDict

class Product(TypedDict):
    name: str
    price: float
    quantity: int

def display_product(product: Product) -> None:
    print(f"Name: {product['name']}")
    print(f"Price: {product['price']}")
    print(f"Quantity: {product['quantity']}")


product: Product = {
    "name": "Biskut",
    "price": 200,
    "quantity": 2
}

display_product(product)
