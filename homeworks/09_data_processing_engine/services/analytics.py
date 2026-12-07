from collections import defaultdict
from pathlib import Path

from models.sale import Status


class SalesAnalytics:
    def __init__(self):
        self.total_sales = 0
        self.completed_sales = 0
        self.total_revenue = 0.0
        self.units_by_product = defaultdict(int)
        self.revenue_by_product = defaultdict(float)
        self.revenue_by_category = defaultdict(float)

    def add_sale(self, sale):
        self.total_sales += 1
        if sale.status == Status.COMPLETED:
            revenue = sale.quantity * sale.price
            self.completed_sales += 1
            self.total_revenue += revenue
            self.units_by_product[sale.product] += sale.quantity
            self.revenue_by_product[sale.product] += revenue
            self.revenue_by_category[sale.category] += revenue

    @property
    def average_revenue(self):
        try:
            return self.total_revenue / self.completed_sales
        except ZeroDivisionError:
            return 0

    @property
    def most_popular_product(self):
        best_product = None
        best_quantity = 0
        for product, quantity in self.units_by_product.items():
            if quantity > best_quantity:
                best_product = product
                best_quantity = quantity
        return best_product

    @property
    def top_category(self):
        return max(self.revenue_by_category, key=self.revenue_by_category.get, default=None)

    def top_products(self, n=5):
        return sorted(self.revenue_by_product.items(),
                      key=lambda item: item[1], reverse=True)[:n]

    def build_report(self):
        line = "=" * 37
        lines = [
            "========== SALES ANALYTICS ==========",
            f"Total sales: {self.total_sales}",
            f"Total revenue: {self.total_revenue:.2f}",
            f"Average check: {self.average_revenue:.2f}",
            "",
            f"Most popular product: {self.most_popular_product or 'N/A'}",
            f"Highest revenue category: {self.top_category or 'N/A'}",
            "",
            "Top 5 products:",
        ]
        for i, (name, revenue) in enumerate(self.top_products(5), start=1):
            lines.append(f"{i}. {name} - {revenue:.2f}")
        lines.append(line)
        return "\n".join(lines)

    def save_report(self, path):
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(self.build_report() + "\n", encoding="utf-8")
