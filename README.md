# Orgzaar

Etkinlik organizasyon hizmetleri rezervasyon sistemi için Flask REST API.

## Özellikler

- Hizmet listesi görüntüleme
- Rezervasyon oluşturma
- Veri doğrulama
- Logging sistemi
- Unit testler

## Kurulum

```bash
# Sanal ortam oluştur
python -m venv venv

# Sanal ortamı aktifleştir
# Windows için:
venv\Scripts\activate
# Linux/Mac için:
# source venv/bin/activate

# Bağımlılıkları yükle
pip install -r requirements.txt
```

## Çalıştırma

```bash
python run.py
```

API `http://localhost:5000` adresinde çalışacaktır.

## API Endpoints

### Health Check
```
GET /health
```

### Hizmetleri Listele
```
GET /api/v1/services
```

### Rezervasyon Oluştur
```
POST /api/v1/bookings
Content-Type: application/json

{
    "service_ids": [1, 2],
    "event_date": "2025-12-31",
    "notes": "Özel notlar"
}
```

## Test

```bash
python -m unittest tests/test_api.py
```

## Lisans

MIT

