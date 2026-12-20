from pprint import pprint
from adea.ingestion.csv_loader import load_csv
from adea.validation.data_quality import generate_quality_report

orders = load_csv("data/sample/orders.csv")
quality_report = generate_quality_report(orders)

print("\n========== ADEA DATA QUALITY REPORT ==========")
pprint(quality_report)
print("==============================================")