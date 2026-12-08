import sqlite3

db_path = 'maps_for_orientiring.db'

with sqlite3.connect(db_path) as conn:
	print(conn.in_transaction)