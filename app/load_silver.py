from psycopg.types.json import Json
from app.db import get_connection


def load_silver(df):
    conn = get_connection()
    cur = conn.cursor()

    query = """
    INSERT INTO silver_currency_rates (
        currency_code,
        currency_name,
        nominal,
        rate,
        rate_per_unit,
        diff,
        change_direction,
        is_appreciated,
        is_depreciated,
        rate_date
    )
    VALUES (
        %s,%s,%s,%s,%s,%s,%s,%s,%s,%s
    )
    ON CONFLICT (currency_code, rate_date)
    DO UPDATE SET
        currency_name = EXCLUDED.currency_name,
        nominal = EXCLUDED.nominal,
        rate = EXCLUDED.rate,
        rate_per_unit = EXCLUDED.rate_per_unit,
        diff = EXCLUDED.diff,
        change_direction = EXCLUDED.change_direction,
        is_appreciated = EXCLUDED.is_appreciated,
        is_depreciated = EXCLUDED.is_depreciated,
        loaded_at = NOW();
    """

    data = []

    for _, row in df.iterrows():
        data.append(
            (
                str(row["currency_code"]),
                str(row["currency_name_en"]),
                int(row["nominal"]),
                float(row["rate"]),
                float(row["rate_per_unit"]),
                float(row["diff"]),
                str(row["change_direction"]),
                bool(row["is_appreciated"]),
                bool(row["is_depreciated"]),
                row["rate_date"],
            )
        )

    cur.executemany(query, data)

    conn.commit()

    print(f"✅ Silver table loaded: {len(data)} rows")

    cur.close()
    conn.close()