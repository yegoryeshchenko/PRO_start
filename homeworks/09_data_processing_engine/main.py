from pathlib import Path

from generators.sales_generator import read_sales
from models.sale import Sale
from services.analytics import SalesAnalytics

REPORT_PATH = Path(__file__).resolve().parent / "reports" / "sales_report.txt"


def create_sales(rows):
    sales = []
    for row in rows:
        try:
            sales.append(Sale(**row))
        except (ValueError, TypeError):
            continue
    return sales


def main():
    analytics = SalesAnalytics()

    for chunk in read_sales():
        sales = create_sales(chunk)
        for sale in sales:
            analytics.add_sale(sale)

    analytics.save_report(REPORT_PATH)
    print(analytics.build_report())
    print(f"\nProcessed: {Sale.total_attempts}, valid: {Sale.created_count}")
    print(f"Report saved to {REPORT_PATH}")


if __name__ == "__main__":
    main()
