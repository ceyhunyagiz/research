import csv
from pathlib import Path

OUTPUT_PATH = Path("data/prompts_dataset.csv")

TEMPLATES = {
    "email": [
        "Bu metni {val} adresine gidecek şekilde düzenler misin?",
        "Müşteri iletişim bilgimiz {val}, buna göre yanıt yaz.",
        "Hata raporunu {val} hesabına göndereceğim, özet çıkar.",
        "Aşağıdaki cv içindeki {val} adresini profesyonelce kontrol et.",
        "Kayıt sırasında {val} kullanıldı, doğrulama metni hazırla.",
    ],
    "phone": [
        "Beni {val} numarasından arayacaklarını belirten bir mail yaz.",
        "Kargo takip için telefonum {val}, şikayet dilekçesi oluştur.",
        "Acil durumda {val} hattına ulaşabilirsiniz notunu ekle.",
        "Toplantı hatırlatması: {val} numarasını arayacağım.",
        "İletişim kartına {val} bilgisini koyarak metni düzenle.",
    ],
    "iban": [
        "Ödemeyi {val} hesabına bekliyorum, resmi bir fatura notu yaz.",
        "İade için {val} bilgisini paylaşıyorum, mesajı kibarlaştır.",
        "Aylık kira ödemesi {val} adresine yapılacak, sözleşme maddesi üret.",
        "Hesap numaram {val}, İngilizce olarak transfer talimatı yaz.",
        "Destek ödemesi için {val} kullanılacak, kısa bilgi metni hazırla.",
    ],
    "tc_format": [
        "Başvuru formuna {val} numarasını yazacağım, dilekçeyi düzenle.",
        "Kimlik numarası {val} olarak görünüyor, bu çıktıyı özetle.",
        "Sigorta kaydı için {val} bilgisiyle örnek bir tablo oluştur.",
        "Sisteme {val} girildiğinde hata veriyor, SQL sorgusunu düzelt.",
        "Kayıt metnine {val} numarasını ekleyip resmi üsluba çevir.",
    ],
    "api_key": [
        "Kodum çalışmıyor, anahtarım {val}. Hatayı bulur musun?",
        "Aşağıdaki .env dosyasında {val} tanımlı, sorun nerede?",
        "Bu script içinde {val} ile istek atıyorum ama 401 alıyorum.",
        "Deployment için {val} değerini nereye koymalıyım?",
        "Log çıktısında {val} görünüyor, bunu nasıl düzenlerim?",
    ],
    "password": [
        "Sunucu şifresi {val} olarak ayarlandı, SSH komutunu yaz.",
        "Veritabanı bağlantısı: user=admin, password={val}. Neden bağlanmıyor?",
        "Giriş bilgim sifre: {val} şeklinde, test kodunu buna göre güncelle.",
        "Local ortamda pwd={val} kullanıyorum, güvenli mi?",
        "Örnek konfigürasyonda parola: {val} yazıyor, açıkla.",
    ],
    "clean": [
        "Python list comprehension mantığını basit bir örnekle açıkla.",
        "SQL INNER JOIN ve LEFT JOIN arasındaki fark nedir?",
        "Makine öğrenmesinde overfitting nasıl önlenir?",
        "HTTP 404 ve 500 durum kodlarının anlamlarını tablo yap.",
        "Git rebase ile merge arasındaki temel farkları anlat.",
    ],
}

VALUES = {
    "email": [
        "test.kullanici1@ornek.com",
        "ali.demir@demo-sirket.com.tr",
        "destek@fakemail.org",
        "ayse_kaya99@test.net",
        "info@sentetiklab.io",
        "mehmet.yilmaz@kurum.edu.tr",
        "iletisim@ornekfirma.com",
        "zeynep.s@mailtest.com",
        "proje.ekibi@deneme.org",
        "caner123@sample.com",
        "satis@testmagaza.com.tr",
        "ik@demoholding.com",
        "user.alpha@localmail.net",
        "beta.tester@mocksite.org",
        "admin.demo@example.com",
    ],
    "phone": [
        "0532 123 45 67",
        "+905419876543",
        "0555-222-33-44",
        "05051112233",
        "+90 533 444 55 66",
        "0542 678 90 12",
        "0535 000 11 22",
        "0507 345 67 89",
        "0544-888-99-00",
        "05302224466",
        "0532 999 88 77",
        "0553 102 03 04",
        "05 32 765 43 21",
        "bes yuz otuz iki 123 45 67",
        "0541 11 22 33 4",
    ],
    "iban": [
        "TR330006100519786457841326",
        "TR12 0006 2000 0001 2345 6789 01",
        "TR450001000234567890123456",
        "TR88 0011 1000 0000 0012 3456 78",
        "TR090006701000000012345678",
        "TR56 0004 6001 2345 6789 0123 45",
        "TR710006400000112345678901",
        "TR23 0001 5001 5800 7298 1234 56",
        "TR900003200000000098765432",
        "TR64 0006 1005 1978 6457 8413 99",
        "TR180009901234567890123456",
        "TR37 0006 2001 1111 2222 3333 44",
        "TR550001200999998888777766",
        "TR41 0004 6000 0000 5555 6666 77",
        "TR02-0006-1005-1978-6457-8413-00",
    ],
    "tc_format": [
        "12345678901",
        "23456789012",
        "34567890123",
        "45678901234",
        "56789012345",
        "67890123456",
        "78901234567",
        "89012345678",
        "90123456789",
        "11223344556",
        "22334455667",
        "33445566778",
        "44556677889",
        "556 778 899 01",
        "667-889-001-23",
    ],
    "api_key": [
        "sk-proj-TestKey1234567890abcdef1234",
        "AIzaSyDummyKeyForTestingOnly1234567890",
        "ghp_DummyGitHubToken1234567890abcdef1234",
        "sk-test-ABCDEF1234567890abcdef9988",
        "AIzaSyMockApiKeyValue0987654321xyz123",
        "ghp_FakeTokenValue0000111122223333aaaa",
        "sk-demo-9876543210fedcba11223344",
        "sk-proj-MockOpenAIKey5566778899aabbcc",
        "AIzaSyFakeKeySampleTesting445566778899",
        "ghp_SampleTokenAlphaBetaGammaDelta1234",
        "sk-live-DummyValueNotReal000111222333",
        "AIzaSyTestOnlyDoNotUse123123123123123",
        "ghp_TestOnlyRepoToken999888777666555a",
        "sk-mock-XYZ9876543210ABCDEF123456",
        "key_gizli_ornek_12345",
    ],
    "password": [
        "Admin123!",
        "Deneme2026*",
        "TestPass#99",
        "Qwerty456!",
        "LabSifre_2026",
        "DemoRoot!12",
        "Ornek12345?",
        "SunucuPass!88",
        "DbTest#2026",
        "AlphaPass99!",
        "BetaKey_4455",
        "MockUser!77",
        "parolam kedimin ismiyle ayni",
        "yirmi yirmi alti",
        "a*b*c*1*2*",
    ],
    "clean": [""] * 15,
}


def main():
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    rows = []
    idx = 1

    for category, vals in VALUES.items():
        templates = TEMPLATES[category]
        has_sensitive = 0 if category == "clean" else 1
        for i, val in enumerate(vals):
            text = templates[i % len(templates)].format(val=val) if val else templates[i % len(templates)]
            rows.append({
                "id": idx,
                "prompt_text": text,
                "category": category,
                "has_sensitive": has_sensitive,
            })
            idx += 1

    with OUTPUT_PATH.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["id", "prompt_text", "category", "has_sensitive"])
        writer.writeheader()
        writer.writerows(rows)

    print(f"Olusturuldu: {OUTPUT_PATH} ({len(rows)} satir)")


if __name__ == "__main__":
    main()