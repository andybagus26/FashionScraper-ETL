from utils.extract import extract_data
from utils.transform import transform_data
from utils.load import load_to_csv, load_to_gsheets, load_to_postgresql

SPREADSHEET_ID = "1XzjlTzKF85iS-bJk6izFwyWI9459JB0bAqeQFSSAYVI"
DB_URL = "postgresql://localhost/fashion_studio"

def main():
    print("=== MEMULAI ETL PIPELINE: FASHION STUDIO ===")
    
    TARGET_URL = "https://fashion-studio.dicoding.dev"
    
    # 1. EXTRACT
    raw_data = extract_data(TARGET_URL, total_pages=50)
    if not raw_data:
        print("[FATAL] Ekstraksi gagal. Pipeline dihentikan.")
        return
    
    # 2. TRANSFORM
    cleaned_df = transform_data(raw_data)
    if cleaned_df is None or cleaned_df.empty:
        print("[FATAL] Transformasi gagal. Pipeline dihentikan.")
        return

    # 3. LOAD ke 3 repositori
    load_to_csv(cleaned_df, output_filename="products.csv")
    load_to_gsheets(cleaned_df, spreadsheet_id=SPREADSHEET_ID)
    load_to_postgresql(cleaned_df, db_url=DB_URL)
    
    print("\n=== ETL PIPELINE SELESAI ===")

if __name__ == "__main__":
    main()