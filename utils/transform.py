import pandas as pd

def transform_data(raw_data):
    print("\n[INFO] Memulai proses Transform...")
    
    if not raw_data:
        print("[WARNING] Tidak ada data mentah untuk ditransformasi.")
        return None
        
    try:
        df = pd.DataFrame(raw_data)
        df = df.dropna()
        df = df.drop_duplicates()
        
        df = df[df['Title'] != 'Unknown Product']
        df = df[df['Price'] != 'Price Unavailable']
        df = df[~df['Rating'].str.contains('Invalid|Not Rated', na=False, regex=True)]
        
        
        # A. Perbaikan Price
        df['Price'] = df['Price'].str.replace('$', '', regex=False).str.replace(',', '', regex=False)
        df['Price'] = df['Price'].astype(float) * 16000
        
        # B. Perbaikan Rating
        df['Rating'] = df['Rating'].str.replace('Rating:', '', regex=False)
        df['Rating'] = df['Rating'].str.replace('⭐', '', regex=False)
        df['Rating'] = df['Rating'].str.strip()
        df['Rating'] = df['Rating'].str.split(' ').str[0].astype(float)
        
        # C. Perbaikan Colors
        df['Colors'] = df['Colors'].str.extract(r'(\d+)').astype(int)
        
        # D. Pembersihan string Size dan Gender
        df['Size'] = df['Size'].str.replace('Size: ', '', regex=False).astype(str)
        df['Gender'] = df['Gender'].str.replace('Gender: ', '', regex=False).astype(str)
        
        print(f"[SUCCESS] Transformasi selesai. Data bersih yang siap di-load: {len(df)} baris.")
        print("\n=== BUKTI STRUKTUR DATAFRAME ===")
        print(df.info())
        print("\n=== BUKTI 5 DATA PERTAMA ===")
        print(df.head())
        return df
        
    except KeyError as e:
        print(f"[ERROR TRANSFORM] Kolom tidak ditemukan: {e}")
        return None
    except Exception as e:
        print(f"[ERROR TRANSFORM] Terjadi kegagalan saat membersihkan data: {e}")
        return None