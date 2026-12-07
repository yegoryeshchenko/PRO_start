import csv
from pathlib import Path

CSV_PATH = Path(__file__).resolve().parent.parent / "data" / "sales.csv"

def read_sales(batch_size=20):
    with open(CSV_PATH, newline="", encoding="UTF-8") as csvfile:

        reader = csv.DictReader(csvfile)
        batch = []
        for row in reader:
            batch.append(row)
            if len(batch) == batch_size:
                yield batch
                batch = []
        if batch:
            yield batch
