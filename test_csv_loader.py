import logging

from adea.ingestion.csv_loader import load_csv

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

orders = load_csv("data/sample/orders.csv")

print("\nOrders Data:")
print(orders)

print("\nDataset Shape:")
print(orders.shape)