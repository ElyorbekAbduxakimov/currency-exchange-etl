import json

from app.db import get_connection


def load_bronze(data):
    conn = get_connection()
    cur = conn.cursor()

    query = """
INSERT INTO bronze_currency_rates (
    currency_code,
    currency_name_uz,
    currency_name_ru,
    currency_name_en,
    nominal,
    rate,
    diff,
    rate_date,
    source_system,
    raw_json
)
VALUES (
    %s,
    %s,
    %s,
    %s,
    %s,
    %s,
    %s,
    TO_DATE(%s,'DD.MM.YYYY'),
    %s,
    %s::jsonb
)
ON CONFLICT (currency_code, rate_date)
DO UPDATE SET

currency_name_uz = EXCLUDED.currency_name_uz,
currency_name_ru = EXCLUDED.currency_name_ru,
currency_name_en = EXCLUDED.currency_name_en,
nominal = EXCLUDED.nominal,
rate = EXCLUDED.rate,
diff = EXCLUDED.diff,
source_system = EXCLUDED.source_system,
raw_json = EXCLUDED.raw_json,
loaded_at = NOW();
    """

    for row in data:
        cur.execute(
            query,
            (
                row["Ccy"],
                row["CcyNm_UZ"],
                row["CcyNm_RU"],
                row["CcyNm_EN"],
                int(row["Nominal"]),
                float(row["Rate"]),
                float(row["Diff"]),
                row["Date"],
                "CBU_API",
                json.dumps(row),
            ),
        )

    conn.commit()

    cur.close()
    conn.close()