import psycopg2
import pandas as pd
from datetime import datetime

DB_DSN = "host=localhost port=5433 dbname=demo user=postgres password=3289"
CSV_PATH = "./f101_data.csv"


def import_to_v2():
    conn = psycopg2.connect(DB_DSN)
    start = datetime.now()
    try:
        df = pd.read_csv(CSV_PATH, sep=';', dtype=str, keep_default_na=False)

        with conn.cursor() as cur:
            cur.execute("TRUNCATE TABLE dm.dm_f101_round_f_v2;")
        conn.commit()

        columns = list(df.columns)
        with conn.cursor() as cur:
            for _, row in df.iterrows():
                values = [row[c] if pd.notna(row[c]) else None for c in columns]
                placeholders = ','.join(['%s'] * len(columns))
                sql = f"INSERT INTO dm.dm_f101_round_f_v2 ({','.join(columns)}) VALUES ({placeholders})"
                cur.execute(sql, values)
        conn.commit()

        rows_count = len(df)
        status = 'SUCCESS'
        msg = f'Imported {rows_count} rows from {CSV_PATH} into dm.dm_f101_round_f_v2'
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
            """, ('IMPORT_F101_V2', start, end, status, rows_count, msg))
        conn.commit()
        conn.close()
    print(f'{datetime.now()} - {status}: {msg}')


if __name__ == '__main__':
    import_to_v2()