"""Inventory system for managing and tracking stock items."""

import json
import logging
from datetime import datetime
import ast


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Global variable
stock_data = {}


def add_item(item="default", qty=0, logs=None):
    """Add an item and its quantity to the inventory."""
    if logs is None:
        logs = []
    if not isinstance(item, str) or not isinstance(qty, int):
        logging.warning("Invalid input: item must be str and qty must be int.")
        return
    stock_data[item] = stock_data.get(item, 0) + qty
    logs.append(f"{datetime.now()}: Added {qty} of {item}")
    logging.info("Added %s of %s.", qty, item)


def remove_item(item, qty):
    """Remove an item from the inventory safely."""
    try:
        stock_data[item] -= qty
        if stock_data[item] <= 0:
            del stock_data[item]
            logging.info("Removed %s from stock.", item)
    except KeyError:
        logging.warning("Attempted to remove non-existent item: %s", item)
    except TypeError:
        logging.warning("Invalid quantity type for removal: %s", qty)


def get_qty(item):
    """Return the quantity of a given item."""
    return stock_data.get(item, 0)


def load_data(file="inventory.json"):
    """Load inventory data from a file and return it."""
    try:
        with open(file, "r", encoding="utf-8") as f:
            data = json.load(f)
        logging.info("Inventory loaded from %s", file)
        return data
    except FileNotFoundError:
        logging.warning(
            "File not found: %s. Starting with empty inventory.",
            file
        )
        return {}


def save_data(file="inventory.json"):
    """Save current inventory to a file."""
    with open(file, "w", encoding="utf-8") as f:
        json.dump(stock_data, f, indent=4)
    logging.info("Inventory saved to %s", file)


def print_data():
    """Print all items in the inventory."""
    print("Items Report")
    for item, qty in stock_data.items():
        print(f"{item} -> {qty}")


def check_low_items(threshold=5):
    """Check for items below a stock threshold."""
    return [item for item, qty in stock_data.items() if qty < threshold]


def main():
    """Main function to demonstrate inventory operations."""
    stock = load_data()  # no global needed
    stock.update(stock_data)  # merge old data into global if any
    stock_data.clear()
    stock_data.update(stock)

    add_item("apple", 10)
    add_item("banana", -2)
    add_item(123, "ten")  # invalid types, logged warning
    remove_item("apple", 3)
    remove_item("orange", 1)
    print("Apple stock:", get_qty("apple"))
    print("Low items:", check_low_items())
    save_data()
    print_data()

    expression = "{'message': 'safe eval replacement'}"
    safe_result = ast.literal_eval(expression)
    print(safe_result)


if __name__ == "__main__":
    main()
