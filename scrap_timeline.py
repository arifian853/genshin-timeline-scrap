import httpx
from bs4 import BeautifulSoup
import json
import re

def scrape_genshin_timeline_api():
    url = "https://genshin-impact.fandom.com/api.php"
    
    params = {
        "action": "parse",
        "page": "Timeline",
        "format": "json",
        "disabletoc": 1
    }
    
    print(f"🚀 Menembus Fandom via API: {url}...")

    try:
        response = httpx.get(url, params=params, timeout=20.0)
        response.raise_for_status() 
        
        data = response.json()
        raw_html = data['parse']['text']['*']
        soup = BeautifulSoup(raw_html, "html.parser")
        
        # INI KUNCINYA: Masuk dulu ke dalam kontainer utama!
        content_div = soup.find("div", class_="mw-parser-output")
        if not content_div:
            content_div = soup # Jaga-jaga jika strukturnya root
            
        timeline_data = []
        current_era = "Uncategorized"
        
        print("🔍 Membedah struktur lore...")
        
        # Iterasi dari anak-anak yang ada di dalam content_div
        for element in content_div.find_all(recursive=False):
            tag = element.name
            
            if tag in ['script', 'style', 'div', 'nav', 'figure']:
                continue
                
            text = element.get_text(strip=True, separator=" ")
            if not text:
                continue
                
            # Bersihkan tag yang mengganggu
            text = re.sub(r'\[edit\]', '', text, flags=re.IGNORECASE)
            text = re.sub(r'\[\d+\]', '', text)
            text = re.sub(r'\[Note \d+\]', '', text)
            text = text.strip()
            
            if tag in ['h2', 'h3']:
                current_era = text
            elif tag in ['p', 'ul', 'table']:
                if len(text) > 15:
                    timeline_data.append({
                        "era": current_era,
                        "type": "tabel_data" if tag == 'table' else "paragraf",
                        "content": text
                    })

        output_file = "timeline_mentah.json"
        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(timeline_data, f, ensure_ascii=False, indent=4)
            
        print(f"✅ Selesai! Berhasil mengekstrak {len(timeline_data)} blok informasi.")
        print(f"📂 File berhasil disimpan sebagai: {output_file}")

    except Exception as e:
        print(f"❌ Terjadi kesalahan: {e}")

if __name__ == "__main__":
    scrape_genshin_timeline_api()