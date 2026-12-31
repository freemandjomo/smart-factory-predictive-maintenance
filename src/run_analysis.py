import sqlite3
import pandas as pd

conn = sqlite3.connect("data/maintenance.db")

with open("sql/analysis.sql","r",encoding="utf-8") as f:
    queries = [q.strip() for q in f.read().split(";") if q.strip()]
    
    
    for i, query in enumerate(queries , start=1): 
        print(f"\n---Abfrage {i} ---")
        df = pd.read_sql_query(query, conn)
        print(df.to_string(index=False))
        
        conn.close