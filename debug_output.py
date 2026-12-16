import sqlite3
from pathlib import Path

base = Path(__file__).resolve().parent
conn = sqlite3.connect(base / 'Database' / 'RSgroceries.db')
c = conn.cursor()

queries = [
    ('count products', 'SELECT count(*) FROM products'),
    ('count categories', 'SELECT count(*) FROM category'),
    ('product id min/max', 'SELECT min(product_id), max(product_id) FROM products'),
    ('category counts', 'SELECT category, count(*) FROM products GROUP BY category ORDER BY category'),
]

for label, query in queries:
    print(label)
    for row in c.execute(query):
        print(row)
    print()

print('sample products:')
for row in c.execute('SELECT product_id, product_name, category, product_rate FROM products ORDER BY product_id LIMIT 5'):
    print(row)
conn.close()
