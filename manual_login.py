from DrissionPage import ChromiumPage, ChromiumOptions
import os

def main():
    print("🔓 MANUEL GİRİŞ MODU BAŞLATILIYOR...")
    
    # 1. Profil Yolunu Ayarla (Diğer script ile AYNI yol olmalı)
    current_dir = os.getcwd()
    profile_path = os.path.join(current_dir, "BenimProfilim")
    
    co = ChromiumOptions()
    co.set_user_data_path(path=profile_path)
    
    # 2. HİÇBİR Gizleme Yapma (Tamamen normal Chrome gibi açılsın)
    # Headless YOK, Window Position YOK.
    
    page = ChromiumPage(co)
    
    url = "https://www.sahibinden.com/satilik-daire/istanbul"
    print(f"🚀 {url} adresine gidiliyor...")
    page.get(url)

    print("\n" + "="*50)
    print("🛑 BEKLEME MODU")
    print("Şimdi tarayıcıya git ve şunları yap:")
    print("1. Cloudflare kutucuğu varsa tıkla geç.")
    print("2. 'Giriş Yap' butonuna bas ve hesabına giriş yap.")
    print("3. İlanların listelendiği tabloyu gözünle gör.")
    print("4. Her şey tamamsa buraya gel ve ENTER'a bas.")
    print("="*50 + "\n")

    input(">> İşlemleri tamamladım, profili kaydet ve kapat... <<")
    
    print("💾 Profil kaydediliyor...")
    page.quit()
    print("✅ Hazır! Şimdi 'sahibinden_full_scan.py' dosyasını çalıştırabilirsin.")

if __name__ == "__main__":
    main()