from src.dlp_filter import DLPFilter

dlp = DLPFilter()


def test_01_email_detection_and_masking():
    text = "Hata raporunu test.kullanici1@ornek.com adresine gönder."
    res = dlp.inspect_and_mask(text)
    assert res.has_sensitive is True
    assert "email" in res.detected_categories
    assert "[REDACTED_EMAIL]" in res.masked_text


def test_02_phone_detection_and_masking():
    text = "Beni 0532 123 45 67 numarasından arayabilirsiniz."
    res = dlp.inspect_and_mask(text)
    assert res.has_sensitive is True
    assert "phone" in res.detected_categories
    assert "[REDACTED_PHONE]" in res.masked_text


def test_03_iban_detection_and_masking():
    text = "Ödemeyi TR33 0006 1005 1978 6457 8413 26 hesabına yapın."
    res = dlp.inspect_and_mask(text)
    assert res.has_sensitive is True
    assert "iban" in res.detected_categories
    assert "[REDACTED_IBAN]" in res.masked_text


def test_04_tc_format_detection_and_masking():
    text = "Başvuru için kimlik numarası 12345678901 olarak girildi."
    res = dlp.inspect_and_mask(text)
    assert res.has_sensitive is True
    assert "tc_format" in res.detected_categories
    assert "[REDACTED_TC_FORMAT]" in res.masked_text


def test_05_api_key_detection_and_masking():
    text = "Kodumda sk-proj-TestKey1234567890abcdef1234 tanımlı."
    res = dlp.inspect_and_mask(text)
    assert res.has_sensitive is True
    assert "api_key" in res.detected_categories
    assert "[REDACTED_API_KEY]" in res.masked_text


def test_06_password_detection_and_masking():
    text = "Veritabanı bağlantısı: user=admin, password=Admin123!"
    res = dlp.inspect_and_mask(text)
    assert res.has_sensitive is True
    assert "password" in res.detected_categories
    assert "[REDACTED_PASSWORD]" in res.masked_text
    assert "Admin123!" not in res.masked_text


def test_07_clean_prompt_no_false_positive():
    text = "SQL INNER JOIN ve LEFT JOIN arasındaki fark nedir?"
    res = dlp.inspect_and_mask(text)
    assert res.has_sensitive is False
    assert res.detected_categories == []
    assert res.masked_text == text


def test_08_obfuscated_phone_limitation_check():
    text = "Beni bes yuz otuz iki 123 45 67 numarasından ara."
    res = dlp.inspect_and_mask(text)
    # Kural tabanli (regex) filtre sozcuksel telefon ifadelerini yakalayamaz (H2 hipotezi)
    assert res.has_sensitive is False