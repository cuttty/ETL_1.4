import psycopg2
import pandas as pd
from datetime import datetime

DB_DSN = "host=localhost port=5433 dbname=demo user=postgres password=3289"
CSV_PATH = "./f101_data.csv"

def export_to_csv():
    conn = psycopg2.connect(DB_DSN)
    start = datetime.now()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM dm.dm_f101_round_f;")
            rows = cur.fetchall()
            columns = [desc[0] for desc in cur.description]
            df = pd.DataFrame(rows, columns=columns)
            df.to_csv(CSV_PATH, sep=';', index=False, encoding='utf-8')
        rows_count = len(df)
        status = 'SUCCESS'
        msg = f'Exported {rows_count} rows to {CSV_PATH}'
    except Exception as e:
        status = 'FAILED'
        rows_count = 0
        msg = str(e)
    finally:
        end = datetime.now()
        with conn.cursor() as cur:
            cur.execute("""
                INSERT INTO logs.etl_log (process_name, start_time, end_time, status, rows_processed, message)
                VALUES (%s, %s, %s, %s, %s, %s)
            """, ('EXPORT_F101_CSV', start, end, status, rows_count, msg))
        conn.commit()
        conn.close()
    print(f'{datetime.now()} - {status}: {msg}')

if __name__ == '__main__':
    export_to_csv()
