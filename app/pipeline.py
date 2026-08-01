from app.extract import extract_currency_rates
from app.load import load_bronze
from app.transform import transform_bronze_to_silver
from app.load_silver import load_silver


def run_pipeline():
    print("=== EXTRACT ===")
    data = extract_currency_rates()
    print(f"Extracted: {len(data)}")

    print("=== LOAD BRONZE ===")
    load_bronze(data)
    print("Bronze OK")

    print("=== TRANSFORM ===")
    df = transform_bronze_to_silver()
    print(f"Rows: {len(df)}")

    print("=== LOAD SILVER ===")
    load_silver(df)
    print("Silver OK")

    print("\n🎉 Pipeline completed successfully!")


if __name__ == "__main__":
    run_pipeline()