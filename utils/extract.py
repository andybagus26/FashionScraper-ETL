import requests
from bs4 import BeautifulSoup
from datetime import datetime
import time

def extract_data(base_url, total_pages=50):
    print(f"Mulai ekstraksi data dari {base_url}...")
    all_products = []
    
    for page in range(1, total_pages + 1):

        url = base_url if page == 1 else f"{base_url}/page{page}" 
        
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status() 
            soup = BeautifulSoup(response.text, 'html.parser')
            
            product_cards = soup.find_all('div', class_='collection-card') 
            
            for card in product_cards:
                title_elem = card.find('h3', class_='product-title')
                price_elem = card.find('span', class_='price')
                
                title = title_elem.text.strip() if title_elem else None
                price = price_elem.text.strip() if price_elem else None
                
                rating, colors, size, gender = None, None, None, None
                p_tags = card.find_all('p')
                
                for p in p_tags:
                    text = p.text.strip()
                    if "⭐" in text or "Rated" in text: 
                        rating = text.replace("⭐", "").strip()
                    elif "Colors" in text:
                        colors = text
                    elif "Size:" in text:
                        size = text
                    elif "Gender:" in text:
                        gender = text
                
                all_products.append({
                    'Title': title,
                    'Price': price,
                    'Rating': rating,
                    'Colors': colors,
                    'Size': size,
                    'Gender': gender,
                    'Timestamp': datetime.now().isoformat()
                })
                
            print(f"Berhasil mengekstrak Halaman {page} | Jumlah data: {len(product_cards)}")
            time.sleep(0.5) 
            
        except requests.exceptions.RequestException as e:
            print(f"[ERROR] Gagal mengambil halaman {page}: {e}")
            continue 
        except Exception as e:
            print(f"[ERROR] Terjadi kesalahan pada halaman {page}: {e}")
            continue

    print(f"\n[SELESAI] Ekstraksi selesai, Total data kotor terkumpul: {len(all_products)}")
    return all_products