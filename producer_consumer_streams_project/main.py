
from producer_consumer import run_producer_consumer
from analysis import (read_csv_records, total_sales, sales_by_category,
                      top_n_products_by_revenue, monthly_sales,
                      average_unit_price_per_category)

def print_producer_consumer_demo():
    source = [f"item-{i}" for i in range(1, 11)]
    destination = run_producer_consumer(source, delay_producer=0.01, delay_consumer=0.02)
    print("\nProducer-Consumer result:")
    print(destination)

def print_analysis():
    path = 'data/sales_sample.csv'
    records = list(read_csv_records(path))

    print('\n--- Sales Analysis ---')
    print('Total sales:', total_sales(records))

    print('\nSales by category:')
    for k, v in sales_by_category(records).items():
        print(f"  {k}: {v}")

    print('\nTop products by revenue:')
    for prod, rev in top_n_products_by_revenue(records, n=5):
        print(f"  {prod}: {rev}")

    print('\nMonthly sales:')
    for month, val in monthly_sales(records).items():
        print(f"  {month}: {val}")

    print('\nAverage unit price per category:')
    for cat, avg in average_unit_price_per_category(records).items():
        print(f"  {cat}: {avg}")

if __name__ == '__main__':
    print_producer_consumer_demo()
    print_analysis()
