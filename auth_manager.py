from DrissionPage import ChromiumPage, ChromiumOptions
import os
import sys

# Profillerin saklanacağı ana depo
PROFILES_DIR = "BrowserProfiles"

def create_profile(profile_name, target_url):
    """
    Belirtilen isimde bir tarayıcı profili oluşturur veya var olanı açar.
    """
    # Klasör yoksa oluştur
    if not os.path.exists(PROFILES_DIR):
        os.makedirs(PROFILES_DIR)
    
    # O siteye özel profil yolu: ./BrowserProfiles/sahibinden
    profile_path = os.path.join(os.getcwd(), PROFILES_DIR, profile_name)
    
    print(f"\n📂 Profil Yolu: {profile_path}")
    print(f"🌍 Hedef Site: {target_url}")
    print("🚀 Tarayıcı başlatılıyor... (Lütfen açılan pencerede GİRİŞ YAPIN)")

    # Tarayıcı Ayarları
    co = ChromiumOptions()
    co.set_user_data_path(path=profile_path)
    # Headless değil, Ninja değil, NORMAL açıyoruz ki insan rahatça giriş yapsın.
    
    page = ChromiumPage(co)
    page.get(target_url)

    print("\n" + "="*60)
    print(f"🛑 [{profile_name.upper()}] İÇİN OTURUM AÇMA MODU")
    print("1. Tarayıcıda 'Login' işlemlerini tamamla.")
    print("2. 'Ben robot değilim' kutularını geç.")
    print("3. Hedef veriyi (Tabloyu/Listeyi) gözünle gör.")
    print("4. Her şey tamamsa buraya gelip ENTER'a bas.")
    print("="*60 + "\n")

    input(">> İşlemleri tamamladım, profili kaydet ve kapat... <<")
    
    page.quit()
    print(f"✅ '{profile_name}' profili başarıyla kaydedildi!")
    print(f"ℹ️ Artık botlarını çalıştırırken profil yolu olarak '{PROFILES_DIR}/{profile_name}' kullanabilirsin.")

def main():
    print("🔐 UNIVERSAL AUTH MANAGER v1.0")
    print("-" * 30)
    
    print("Hangi site için kimlik oluşturacaksın?")
    print("Örnek: sahibinden, linkedin, instagram")
    name = input("Profil İsmi (Türkçe karakter kullanma): ").strip()
    
    if not name:
        print("İsim boş olamaz!")
        return

    url = input("Hedef URL (Örn: https://www.sahibinden.com): ").strip()
    
    if not url.startswith("http"):
        print("Hata: URL 'http' veya 'https' ile başlamalı.")
        return

    create_profile(name, url)

if __name__ == "__main__":
    main()