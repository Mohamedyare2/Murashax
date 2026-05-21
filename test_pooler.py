import psycopg2

try:
    conn = psycopg2.connect('postgresql://postgres.lqwdozfysljcmepyknyr:Naqiyoroob4%24@aws-0-eu-west-1.pooler.supabase.com:6543/postgres')
    cursor = conn.cursor()
    cursor.execute("SELECT table_name FROM information_schema.tables WHERE table_schema='public'")
    rows = cursor.fetchall()
    print("TABLES:")
    for row in rows:
        print(row[0])
except Exception as e:
    print(f"FAILED: {e}")
