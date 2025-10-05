# 🤖 AI Chatbot - Gemini Powered

Modern ve şık bir AI chatbot uygulaması. FastAPI backend ve Bootstrap 5 ile oluşturulmuş responsive arayüz ile gerçek zamanlı streaming yanıtlar sunar.

![Chatbot Ana Ekran](screenshots/main-screen.png)

## ✨ Özellikler

### 🎨 Modern Arayüz
- **Responsive Tasarım**: Mobil ve masaüstü uyumlu
- **Gradient Temalar**: Göz alıcı renk geçişleri
- **Smooth Animasyonlar**: Akıcı geçişler ve efektler
- **Bootstrap 5.3**: Modern UI bileşenleri
- **Bootstrap Icons**: Profesyonel ikon seti

### 💬 Chat Özellikleri
- **Gerçek Zamanlı Streaming**: AI yanıtları kelime kelime görünür
- **Server-Sent Events (SSE)**: Hızlı ve verimli iletişim
- **Conversation History**: Sohbet geçmişi yönetimi
- **Typing Indicator**: AI yanıt verirken animasyonlu gösterge
- **Quick Suggestions**: Hızlı başlangıç için örnek sorular
- **Auto-scroll**: Yeni mesajlarda otomatik kaydırma

### 🚀 Teknik Özellikler
- **FastAPI**: Modern ve hızlı Python web framework
- **Google Gemini AI**: Güçlü dil modeli
- **Async/Await**: Asenkron programlama
- **SSE Starlette**: Server-Sent Events desteği
- **Pydantic**: Veri validasyonu
- **Poetry**: Dependency yönetimi

## 📸 Ekran Görüntüleri

### Ana Ekran
![Ana Ekran](screenshots/main-screen.png)

### Chat Örnekleri
![Chat Örneği 1](screenshots/chat-example-1.png)

### Mobil Görünüm
<div style="display: flex; gap: 10px;">
  <img src="screenshots/mobile-view-1.png" width="250" alt="Mobil Görünüm 1">
</div>

## 🛠️ Kurulum

### Gereksinimler
- Python 3.12 veya üzeri
- Poetry (Python dependency manager)
- Google Gemini API Key

### 1. Projeyi Klonlayın

```bash
git clone <repo-url>
cd fastapi-openai-sse-stream-chatbot
```

### 2. Bağımlılıkları Yükleyin

```bash
poetry install
```

### 3. Environment Variables

Bir `.env` dosyası oluşturun ve aşağıdaki değerleri ekleyin:

```bash
GEMINI_API_KEY=your_gemini_api_key_here
```

**Gemini API Key almak için:**
1. [Google AI Studio](https://makersuite.google.com/app/apikey) adresine gidin
2. Yeni bir API key oluşturun
3. `.env` dosyasına ekleyin

## 🚀 Kullanım

### Development Sunucusunu Başlatın

```bash
poetry run uvicorn app.main:app --reload
```

Uygulama `http://localhost:8000` adresinde çalışmaya başlayacak.

### Production için

```bash
poetry run uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

## 📁 Proje Yapısı

```
fastapi-openai-sse-stream-chatbot/
├── app/
│   ├── __init__.py
│   └── main.py              # FastAPI uygulaması ve endpoint'ler
├── static/
│   └── index.html           # Chat arayüzü (HTML + CSS + JS)
├── screenshots/             # Ekran görüntüleri
├── tests/
│   ├── __init__.py
│   └── test_main.py         # Test dosyaları
├── .env                     # Environment variables (git'e eklenmez)
├── pyproject.toml           # Poetry bağımlılıkları
├── poetry.lock              # Lock dosyası
└── README.md
```

## 🔌 API Endpoints

### `GET /`
Chat arayüzünü serve eder.

**Response:** HTML sayfası

---

### `POST /chat`
Chat mesajları gönderir ve streaming yanıt alır.

**Request Body:**
```json
{
  "messages": [
    {
      "role": "system",
      "content": "You are a helpful assistant."
    },
    {
      "role": "user",
      "content": "Merhaba!"
    }
  ]
}
```

**Response:** Server-Sent Events stream

## 🧪 Test

Testleri çalıştırmak için:

```bash
poetry run pytest
```

Detaylı çıktı ile:

```bash
poetry run pytest -v
```

Coverage ile:

```bash
poetry run pytest --cov=app
```

## 🎯 Kullanım Örnekleri

### Python ile API Kullanımı

```python
import requests
import json

url = "http://localhost:8000/chat"
headers = {"Content-Type": "application/json"}
data = {
    "messages": [
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Python nedir?"}
    ]
}

response = requests.post(url, headers=headers, json=data, stream=True)

for line in response.iter_lines():
    if line:
        if line.startswith(b'data: '):
            data = line[6:]
            if data == b'[DONE]':
                break
            print(json.loads(data))
```

### JavaScript ile API Kullanımı

```javascript
const eventSource = new EventSource('/chat');

eventSource.onmessage = (event) => {
    if (event.data === '[DONE]') {
        eventSource.close();
        return;
    }
    
    const data = JSON.parse(event.data);
    console.log(data.choices[0].delta.content);
};
```

## 🎨 Arayüz Özellikleri

- **Auto-resize Textarea**: Mesaj uzadıkça otomatik büyür
- **Keyboard Shortcuts**: 
  - `Enter`: Mesaj gönder
  - `Shift + Enter`: Yeni satır
- **Welcome Screen**: İlk açılışta hoş geldin ekranı
- **Quick Actions**: Öneri çipleri ile hızlı başlangıç
- **Clear Chat**: Sohbeti temizleme butonu
- **Status Indicator**: Bağlantı durumu göstergesi
- **Smooth Scrolling**: Yumuşak kaydırma animasyonları

## 🔧 Teknoloji Stack

### Backend
- **FastAPI**: Yüksek performanslı web framework
- **Uvicorn**: ASGI server
- **SSE Starlette**: Server-Sent Events
- **OpenAI SDK**: Gemini API entegrasyonu
- **Pydantic**: Veri validasyonu
- **Python-dotenv**: Environment variable yönetimi

### Frontend
- **Vanilla JavaScript**: Framework'süz, hızlı
- **Bootstrap 5.3.2**: UI framework
- **Bootstrap Icons**: İkon seti
- **Google Fonts (Inter)**: Modern tipografi
- **EventSource API**: SSE istemcisi

## 🌟 Gelecek Özellikler

- [ ] Kullanıcı kimlik doğrulama
- [ ] Chat geçmişi kaydetme (Database)
- [ ] Markdown desteği (kod blokları, listeler)
- [ ] Dosya yükleme ve analiz
- [ ] Ses girişi (Speech-to-Text)
- [ ] Çoklu dil desteği
- [ ] Tema değiştirme (Light/Dark mode)
- [ ] Chat export (PDF, TXT)
- [ ] Model seçimi (Gemini Flash, Pro vs.)

## 📝 Lisans

Bu proje MIT lisansı altında lisanslanmıştır.

## 👨‍💻 Geliştirici

Sorularınız veya önerileriniz için issue açabilirsiniz.

## 🙏 Teşekkürler

- [FastAPI](https://fastapi.tiangolo.com/)
- [Google Gemini](https://ai.google.dev/)
- [Bootstrap](https://getbootstrap.com/)
- [Poetry](https://python-poetry.org/)

---

⭐ Projeyi beğendiyseniz yıldız vermeyi unutmayın!
