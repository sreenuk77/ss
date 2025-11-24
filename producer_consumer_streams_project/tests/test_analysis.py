
import io
from analysis import (read_csv_records, total_sales, sales_by_category,
                      top_n_products_by_revenue, monthly_sales,
                      average_unit_price_per_category)

SAMPLE_CSV = """order_id,date,product,category,unit_price,quantity,country
1,2023-01-01,A,Cat1,10.0,2,IN
2,2023-01-02,B,Cat2,20.0,1,IN
3,2023-02-01,A,Cat1,10.0,1,IN
"""

def _records():
    return list(read_csv_records(io.StringIO(SAMPLE_CSV)))

def test_total_sales():
    recs = _records()
    assert abs(total_sales(recs) - (10.0*2 + 20.0*1 + 10.0*1)) < 1e-6

def test_sales_by_category():
    recs = _records()
    s = sales_by_category(recs)
    assert abs(s['Cat1'] - (10.0*2 + 10.0*1)) < 1e-6
    assert abs(s['Cat2'] - (20.0*1)) < 1e-6

def test_top_n_products_by_revenue():
    recs = _records()
    top = top_n_products_by_revenue(recs, n=2)
    assert top[0][0] == 'A'

def test_monthly_sales():
    recs = _records()
    ms = monthly_sales(recs)
    assert '2023-01' in ms and '2023-02' in ms

def test_average_unit_price_per_category():
    recs = _records()
    avg = average_unit_price_per_category(recs)
    assert abs(avg['Cat1'] - 10.0) < 1e-6
