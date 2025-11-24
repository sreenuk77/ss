
import csv
from collections import defaultdict
from datetime import datetime
from typing import Iterable, Dict, List, Tuple

Record = Dict[str, str]

def read_csv_records(file_or_path) -> Iterable[Record]:
    if hasattr(file_or_path, 'read'):
        f = file_or_path
    else:
        f = open(file_or_path, 'r', newline='')
    try:
        reader = csv.DictReader(f)
        for row in reader:
            yield row
    finally:
        if not hasattr(file_or_path, 'read'):
            f.close()

def _to_sales_amount(rec: Record) -> float:
    return float(rec['unit_price']) * int(rec['quantity'])

def total_sales(records: Iterable[Record]) -> float:
    return sum(_to_sales_amount(r) for r in records)

def sales_by_category(records: Iterable[Record]) -> Dict[str, float]:
    totals = defaultdict(float)
    for r in records:
        totals[r['category']] += _to_sales_amount(r)
    return dict(totals)

def top_n_products_by_revenue(records: Iterable[Record], n: int = 3):
    totals = defaultdict(float)
    for r in records:
        totals[r['product']] += _to_sales_amount(r)
    return sorted(totals.items(), key=lambda kv: kv[1], reverse=True)[:n]

def monthly_sales(records: Iterable[Record]):
    totals = defaultdict(float)
    for r in records:
        date = datetime.strptime(r['date'], '%Y-%m-%d')
        key = date.strftime('%Y-%m')
        totals[key] += _to_sales_amount(r)
    return dict(totals)

def average_unit_price_per_category(records: Iterable[Record]):
    sums = defaultdict(float)
    counts = defaultdict(int)
    for r in records:
        sums[r['category']] += float(r['unit_price'])
        counts[r['category']] += 1
    return {cat: (sums[cat] / counts[cat]) for cat in sums}
