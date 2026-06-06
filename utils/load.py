import pandas as pd
import gspread
from oauth2client.service_account import ServiceAccountCredentials
from sqlalchemy import create_engine

# Simpan ke CSV
def load_to_csv(df, output_filename="products.csv"):
    print("\n[INFO] Memulai proses Load ke CSV...")
    
    if df is None or df.empty:
        print("[WARNING] DataFrame kosong. Membatalkan proses Load CSV.")
        return False
        
    try:
        df.to_csv(output_filename, index=False)
        print(f"[SUCCESS] Data berhasil disimpan ke file: {output_filename}")
        return True
    except PermissionError:
        print(f"[ERROR CSV] File '{output_filename}' sedang dibuka. Tutup filenya dulu!")
        return False
    except Exception as e:
        print(f"[ERROR CSV] Gagal menyimpan CSV: {e}")
        return False


# Simpan ke Google Sheets
def load_to_gsheets(df, spreadsheet_id, credentials_file="google-sheets-api.json"):
    print("\n[INFO] Memulai proses Load ke Google Sheets...")
    
    if df is None or df.empty:
        print("[WARNING] DataFrame kosong. Membatalkan proses Load Google Sheets.")
        return False

    try:
        scope = [
            "https://spreadsheets.google.com/feeds",
            "https://www.googleapis.com/auth/drive"
        ]
        creds = ServiceAccountCredentials.from_json_keyfile_name(credentials_file, scope)
        client = gspread.authorize(creds)
        
        spreadsheet = client.open_by_key(spreadsheet_id)
        worksheet = spreadsheet.sheet1
        
        worksheet.clear()
        
        data_to_upload = [df.columns.tolist()] + df.values.tolist()
        worksheet.update(data_to_upload)
        
        print(f"[SUCCESS] Data berhasil disimpan ke Google Sheets!")
        return True
    except FileNotFoundError:
        print(f"[ERROR GSHEETS] File credentials '{credentials_file}' tidak ditemukan.")
        return False
    except gspread.exceptions.SpreadsheetNotFound:
        print(f"[ERROR GSHEETS] Spreadsheet ID '{spreadsheet_id}' tidak ditemukan.")
        return False
    except Exception as e:
        print(f"[ERROR GSHEETS] Gagal menyimpan ke Google Sheets: {e}")
        return False

# Simpan ke PostgreSQL
def load_to_postgresql(df, db_url):
    print("\n[INFO] Memulai proses Load ke PostgreSQL...")
    
    if df is None or df.empty:
        print("[WARNING] DataFrame kosong. Membatalkan proses Load PostgreSQL.")
        return False

    try:
        engine = create_engine(db_url)
        df.to_sql('products', engine, if_exists='replace', index=False)
        print(f"[SUCCESS] Data berhasil disimpan ke PostgreSQL, tabel 'products'!")
        return True
    except Exception as e:
        print(f"[ERROR POSTGRESQL] Gagal menyimpan ke PostgreSQL: {e}")
        return False