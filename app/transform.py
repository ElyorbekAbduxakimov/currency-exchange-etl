import pandas as pd

from app.db import get_connection


def transform_bronze_to_silver():

    conn = get_connection()

    query = """
    SELECT
        currency_code,
        currency_name_en,
        nominal,
        rate,
        diff,
        rate_date
    FROM bronze_currency_rates
    """

    df = pd.read_sql(query, conn)

    conn.close()

    df["nominal"] = df["nominal"].astype(int)
    df["rate"] = df["rate"].astype(float)
    df["diff"] = df["diff"].astype(float)

    df["rate_per_unit"] = df["rate"] / df["nominal"]

    df["change_direction"] = df["diff"].apply(
        lambda x:
        "Increased" if x > 0 else
        "Decreased" if x < 0 else
        "No Change"
    )

    df["is_appreciated"] = df["diff"] > 0
    df["is_depreciated"] = df["diff"] < 0

    return df