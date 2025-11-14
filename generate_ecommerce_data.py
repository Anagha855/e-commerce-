import csv
import os
import random
from datetime import datetime, timedelta
from typing import Dict, List


DATA_DIR = "data"
NUM_USERS = 850
NUM_PRODUCTS = 650
NUM_ORDERS = 950

FIRST_NAMES = [
    "Ava",
    "Liam",
    "Noah",
    "Emma",
    "Olivia",
    "Sophia",
    "Isabella",
    "Mia",
    "Charlotte",
    "Amelia",
    "Evelyn",
    "Harper",
    "Ethan",
    "Lucas",
    "Mason",
    "Logan",
    "Elijah",
    "Oliver",
    "Jacob",
    "Michael",
    "Daniel",
    "Henry",
    "Jackson",
    "Sebastian",
    "Aiden",
    "Matthew",
    "Samuel",
    "David",
    "Joseph",
]

LAST_NAMES = [
    "Smith",
    "Johnson",
    "Williams",
    "Brown",
    "Jones",
    "Garcia",
    "Miller",
    "Davis",
    "Rodriguez",
    "Martinez",
    "Hernandez",
    "Lopez",
    "Gonzalez",
    "Wilson",
    "Anderson",
    "Thomas",
    "Taylor",
    "Moore",
    "Jackson",
    "Martin",
    "Lee",
    "Perez",
    "Thompson",
    "White",
    "Harris",
    "Sanchez",
    "Clark",
    "Ramirez",
    "Lewis",
    "Walker",
]

CITIES = [
    "New York",
    "Los Angeles",
    "Chicago",
    "Houston",
    "Phoenix",
    "Philadelphia",
    "San Antonio",
    "San Diego",
    "Dallas",
    "San Jose",
    "Austin",
    "Jacksonville",
    "Fort Worth",
    "Columbus",
    "San Francisco",
    "Charlotte",
    "Indianapolis",
    "Seattle",
    "Denver",
    "Boston",
]

GENDERS = ["Female", "Male", "Non-binary", "Prefer not to say"]

CATEGORY_TEMPLATES: Dict[str, Dict[str, List[str]]] = {
    "Electronics": {
        "names": [
            "Wireless Earbuds",
            "Noise Cancelling Headphones",
            "Smart Watch",
            "Portable Speaker",
            "4K Monitor",
            "Gaming Mouse",
            "Mechanical Keyboard",
            "Bluetooth Tracker",
        ],
        "price_range": [49, 499],
    },
    "Home & Kitchen": {
        "names": [
            "Air Fryer",
            "Blender",
            "Espresso Maker",
            "Robot Vacuum",
            "Cookware Set",
            "Smart Thermostat",
            "Essential Oil Diffuser",
            "Water Filter Pitcher",
        ],
        "price_range": [29, 349],
    },
    "Fashion": {
        "names": [
            "Slim Fit Jeans",
            "Athletic Sneakers",
            "Leather Jacket",
            "Designer Handbag",
            "Cashmere Sweater",
            "Performance T-Shirt",
            "Yoga Pants",
            "Winter Coat",
        ],
        "price_range": [19, 299],
    },
    "Beauty": {
        "names": [
            "Hydrating Serum",
            "Matte Lipstick",
            "Moisturizing Cream",
            "Hair Styling Kit",
            "Facial Cleansing Brush",
            "Sunscreen SPF 50",
            "Fragrance Mist",
            "Nail Care Set",
        ],
        "price_range": [12, 149],
    },
    "Sports & Outdoors": {
        "names": [
            "Fitness Tracker",
            "Camping Tent",
            "Hiking Backpack",
            "Mountain Bike Helmet",
            "Inflatable Paddle Board",
            "Adjustable Dumbbells",
            "Running Shoes",
            "Yoga Mat",
        ],
        "price_range": [25, 599],
    },
    "Toys & Games": {
        "names": [
            "STEM Robotics Kit",
            "Building Block Set",
            "Board Game Bundle",
            "Kids Tablet",
            "Remote Control Car",
            "Art & Craft Supplies",
            "Interactive Plush Toy",
            "3D Puzzle",
        ],
        "price_range": [15, 189],
    },
    "Grocery": {
        "names": [
            "Organic Coffee Beans",
            "Protein Snack Box",
            "Gourmet Olive Oil",
            "Herbal Tea Sampler",
            "Breakfast Cereal Variety",
            "Gluten-Free Baking Mix",
            "Imported Chocolate",
            "Artisan Pasta Pack",
        ],
        "price_range": [8, 79],
    },
}

PAYMENT_METHODS = [
    "Credit Card",
    "Debit Card",
    "PayPal",
    "Bank Transfer",
    "UPI",
    "Gift Card",
]

PAYMENT_STATUS_WEIGHTS = {
    "Completed": 0.88,
    "Pending": 0.04,
    "Failed": 0.03,
    "Refunded": 0.05,
}


def ensure_data_dir() -> None:
    os.makedirs(DATA_DIR, exist_ok=True)


def slugify(text: str) -> str:
    return (
        text.lower()
        .replace(" ", "")
        .replace("'", "")
        .replace(".", "")
    )


def weighted_choice(weights: Dict[str, float]) -> str:
    population = list(weights.keys())
    distribution = list(weights.values())
    return random.choices(population, distribution, k=1)[0]


def generate_users() -> List[Dict[str, str]]:
    users = []
    for user_id in range(1, NUM_USERS + 1):
        first = random.choice(FIRST_NAMES)
        last = random.choice(LAST_NAMES)
        full_name = f"{first} {last}"
        gender = random.choice(GENDERS)
        age = random.randint(18, 70)
        city = random.choice(CITIES)
        email = f"{slugify(full_name)}{random.randint(1, 999)}@example.com"
        users.append(
            {
                "user_id": user_id,
                "name": full_name,
                "age": age,
                "gender": gender,
                "email": email,
                "city": city,
            }
        )
    return users


def generate_products() -> List[Dict[str, str]]:
    products = []
    product_id = 1
    categories = list(CATEGORY_TEMPLATES.keys())
    while product_id <= NUM_PRODUCTS:
        category = random.choice(categories)
        template = CATEGORY_TEMPLATES[category]
        base_name = random.choice(template["names"])
        variant = random.choice(["", " Pro", " Mini", " Plus", " XL", " Limited", " Classic"])
        product_name = (base_name + variant).strip()
        price = round(random.uniform(*template["price_range"]), 2)
        products.append(
            {
                "product_id": product_id,
                "product_name": product_name,
                "category": category,
                "price": price,
            }
        )
        product_id += 1
    return products


def generate_orders(user_ids: List[int]) -> List[Dict[str, str]]:
    orders = []
    end_date = datetime.now()
    start_date = end_date - timedelta(days=730)
    for order_id in range(1, NUM_ORDERS + 1):
        user_id = random.choice(user_ids)
        order_date = start_date + timedelta(
            seconds=random.randint(0, int((end_date - start_date).total_seconds()))
        )
        orders.append(
            {
                "order_id": order_id,
                "user_id": user_id,
                "order_date": order_date.strftime("%Y-%m-%d"),
                "total_amount": 0.0,  # placeholder until items are generated
            }
        )
    orders.sort(key=lambda row: row["order_date"])
    return orders


def generate_order_items(
    orders: List[Dict[str, str]], products: List[Dict[str, str]]
) -> List[Dict[str, str]]:
    items: List[Dict[str, str]] = []
    product_lookup = {p["product_id"]: p for p in products}
    order_totals = {order["order_id"]: 0.0 for order in orders}
    order_item_id = 1

    product_ids_pool = list(product_lookup.keys())
    for order in orders:
        num_items = random.randint(1, 5)
        product_ids = random.sample(product_ids_pool, k=num_items)
        for pid in product_ids:
            quantity = random.randint(1, 4)
            price = product_lookup[pid]["price"]
            line_total = price * quantity
            order_totals[order["order_id"]] += line_total
            items.append(
                {
                    "order_item_id": order_item_id,
                    "order_id": order["order_id"],
                    "product_id": pid,
                    "quantity": quantity,
                }
            )
            order_item_id += 1

    for order in orders:
        order["total_amount"] = round(order_totals[order["order_id"]], 2)

    random.shuffle(items)
    return items


def generate_payments(orders: List[Dict[str, str]]) -> List[Dict[str, str]]:
    payments = []
    for order in orders:
        payment_status = weighted_choice(PAYMENT_STATUS_WEIGHTS)
        payment_method = random.choice(PAYMENT_METHODS)
        amount = order["total_amount"] if payment_status != "Failed" else 0.0
        payments.append(
            {
                "payment_id": len(payments) + 1,
                "order_id": order["order_id"],
                "payment_method": payment_method,
                "payment_status": payment_status,
                "amount": round(amount, 2),
            }
        )
    return payments


def write_csv(filename: str, fieldnames: List[str], rows: List[Dict[str, str]]) -> None:
    path = os.path.join(DATA_DIR, filename)
    with open(path, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    random.seed(42)
    ensure_data_dir()

    users = generate_users()
    products = generate_products()
    orders = generate_orders([user["user_id"] for user in users])
    order_items = generate_order_items(orders, products)
    payments = generate_payments(orders)

    write_csv(
        "users.csv",
        ["user_id", "name", "age", "gender", "email", "city"],
        users,
    )
    write_csv(
        "products.csv",
        ["product_id", "product_name", "category", "price"],
        products,
    )
    write_csv(
        "orders.csv",
        ["order_id", "user_id", "order_date", "total_amount"],
        orders,
    )
    write_csv(
        "order_items.csv",
        ["order_item_id", "order_id", "product_id", "quantity"],
        order_items,
    )
    write_csv(
        "payments.csv",
        ["payment_id", "order_id", "payment_method", "payment_status", "amount"],
        payments,
    )


if __name__ == "__main__":
    main()

