import time
import streamlit as st
from google import genai
from google.genai import types
from groq import Groq

# Sayfa tasarımı
st.set_page_config(page_title="ELFEYY | Lotus Arduino Atölyesi", page_icon="🪷")

st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@700&family=Plus+Jakarta+Sans:wght@400;600;700&family=JetBrains+Mono:wght@400;600&display=swap');

    /* ==========================================
       1. FOTOGERÇEKÇİ SU YÜZEYİ & LOTUS ÇİÇEĞİ ARKA PLANI
       ========================================== */
    .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
        font-family: 'Plus Jakarta Sans', sans-serif !important;
        background-color: #031116 !important;
        background-image: 
            /* Üstten Su Yüzeyine Vuran Güneş/Ay Işığı Hüzmesi */
            radial-gradient(ellipse 65% 45% at 50% 12%, rgba(255, 228, 230, 0.22) 0%, rgba(45, 212, 191, 0.08) 48%, transparent 80%),
            /* Gerçekçi Katmanlı Lotus Çiçeği, Damarlı Nilüfer Yaprakları, Su Yansıması & Su Damlacıkları (SVG) */
            url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1600 1000' fill='none'><defs><radialGradient id='waterDepth' cx='50%' cy='55%' r='65%'><stop offset='0%' stop-color='%230d3b46' stop-opacity='0.65'/><stop offset='55%' stop-color='%23051e24' stop-opacity='0.85'/><stop offset='100%' stop-color='%23020b0e' stop-opacity='0.98'/></radialGradient><radialGradient id='bloomGlow' cx='50%' cy='50%' r='50%'><stop offset='0%' stop-color='%23fbcfe8' stop-opacity='0.52'/><stop offset='40%' stop-color='%23f472b6' stop-opacity='0.22'/><stop offset='100%' stop-color='%2304181e' stop-opacity='0'/></radialGradient><linearGradient id='padMain' x1='0%' y1='0%' x2='100%' y2='100%'><stop offset='0%' stop-color='%2310b981' stop-opacity='0.42'/><stop offset='50%' stop-color='%23047857' stop-opacity='0.55'/><stop offset='100%' stop-color='%23022c22' stop-opacity='0.75'/></linearGradient><linearGradient id='padSide' x1='0%' y1='0%' x2='0%' y2='100%'><stop offset='0%' stop-color='%23059669' stop-opacity='0.34'/><stop offset='100%' stop-color='%23022c22' stop-opacity='0.68'/></linearGradient><linearGradient id='petalOuter' x1='50%' y1='0%' x2='50%' y2='100%'><stop offset='0%' stop-color='%23fff1f2' stop-opacity='0.88'/><stop offset='45%' stop-color='%23f472b6' stop-opacity='0.72'/><stop offset='100%' stop-color='%239d174d' stop-opacity='0.82'/></linearGradient><linearGradient id='petalMid' x1='50%' y1='0%' x2='50%' y2='100%'><stop offset='0%' stop-color='%23ffffff' stop-opacity='0.95'/><stop offset='50%' stop-color='%23f9a8d4' stop-opacity='0.82'/><stop offset='100%' stop-color='%23be185d' stop-opacity='0.86'/></linearGradient><linearGradient id='petalInner' x1='50%' y1='0%' x2='50%' y2='100%'><stop offset='0%' stop-color='%23ffffff' stop-opacity='0.98'/><stop offset='65%' stop-color='%23fbcfe8' stop-opacity='0.9'/><stop offset='100%' stop-color='%23db2777' stop-opacity='0.88'/></linearGradient><radialGradient id='goldHeart' cx='50%' cy='50%' r='50%'><stop offset='0%' stop-color='%23fef08a' stop-opacity='0.95'/><stop offset='65%' stop-color='%23f59e0b' stop-opacity='0.85'/><stop offset='100%' stop-color='%23b45309' stop-opacity='0'/></radialGradient></defs><rect width='1600' height='1000' fill='url(%23waterDepth)'/><ellipse cx='800' cy='615' rx='560' ry='115' stroke='rgba(153,246,228,0.14)' stroke-width='2'/><ellipse cx='800' cy='615' rx='430' ry='82' stroke='rgba(251,207,232,0.18)' stroke-width='1.5'/><ellipse cx='800' cy='615' rx='310' ry='55' stroke='rgba(255,255,255,0.16)' stroke-width='1.2'/><g opacity='0.9'><path d='M130,740 C130,685 270,665 370,695 L315,735 L395,732 C385,785 240,805 130,740 Z' fill='url(%23padSide)' stroke='rgba(52,211,153,0.32)' stroke-width='1.5'/><circle cx='245' cy='725' r='4.5' fill='rgba(255,255,255,0.55)'/><circle cx='280' cy='752' r='3' fill='rgba(255,255,255,0.45)'/><path d='M1460,720 C1460,665 1310,645 1205,680 L1265,720 L1185,718 C1195,775 1345,795 1460,720 Z' fill='url(%23padSide)' stroke='rgba(52,211,153,0.32)' stroke-width='1.5'/><circle cx='1340' cy='708' r='4' fill='rgba(255,255,255,0.5)'/><path d='M515,610 C515,540 675,515 800,520 C925,515 1085,540 1085,610 C1085,675 945,705 800,705 C655,705 515,675 515,610 Z' fill='url(%23padMain)' stroke='rgba(110,231,183,0.42)' stroke-width='2'/><path d='M800,610 L555,585 M800,610 L615,665 M800,610 L800,695 M800,610 L985,665 M800,610 L1045,585' stroke='rgba(167,243,208,0.18)' stroke-width='1.4'/><circle cx='610' cy='622' r='5' fill='rgba(255,255,255,0.65)'/><circle cx='995' cy='615' r='4.5' fill='rgba(255,255,255,0.6)'/><circle cx='940' cy='658' r='3.2' fill='rgba(255,255,255,0.5)'/></g><circle cx='800' cy='500' r='340' fill='url(%23bloomGlow)'/><g transform='translate(800,625) scale(1,-0.42)' opacity='0.24'><path d='M0,0 C-110,-15 -210,-65 -245,-135 C-155,-120 -65,-65 0,0 Z' fill='%23f472b6'/><path d='M0,0 C110,-15 210,-65 245,-135 C155,-120 65,-65 0,0 Z' fill='%23f472b6'/><path d='M0,0 C-55,-85 -60,-185 0,-255 C60,-185 55,-85 0,0 Z' fill='%23fbcfe8'/></g><g transform='translate(800,595)'><path d='M0,0 C-125,-8 -230,-52 -265,-118 C-168,-108 -72,-58 0,0 Z' fill='url(%23petalOuter)' stroke='rgba(255,255,255,0.38)' stroke-width='1.4'/><path d='M0,0 C125,-8 230,-52 265,-118 C168,-108 72,-58 0,0 Z' fill='url(%23petalOuter)' stroke='rgba(255,255,255,0.38)' stroke-width='1.4'/><path d='M0,0 C-112,-32 -192,-105 -202,-182 C-122,-148 -52,-75 0,0 Z' fill='url(%23petalOuter)' stroke='rgba(255,255,255,0.42)' stroke-width='1.5'/><path d='M0,0 C112,-32 192,-105 202,-182 C122,-148 52,-75 0,0 Z' fill='url(%23petalOuter)' stroke='rgba(255,255,255,0.42)' stroke-width='1.5'/><path d='M0,0 C-88,-55 -138,-145 -132,-225 C-68,-172 -28,-88 0,0 Z' fill='url(%23petalMid)' stroke='rgba(255,255,255,0.52)' stroke-width='1.6'/><path d='M0,0 C88,-55 138,-145 132,-225 C68,-172 28,-88 0,0 Z' fill='url(%23petalMid)' stroke='rgba(255,255,255,0.52)' stroke-width='1.6'/><ellipse cx='0' cy='-112' rx='46' ry='22' fill='url(%23goldHeart)'/><path d='M-45,-12 C-72,-78 -76,-168 -42,-238 C-12,-175 -8,-85 -14,0 Z' fill='url(%23petalInner)' stroke='rgba(255,255,255,0.62)' stroke-width='1.6'/><path d='M45,-12 C72,-78 76,-168 42,-238 C12,-175 8,-85 14,0 Z' fill='url(%23petalInner)' stroke='rgba(255,255,255,0.62)' stroke-width='1.6'/><path d='M0,4 C-46,-78 -50,-182 0,-262 C50,-182 46,-78 0,4 Z' fill='url(%23petalInner)' stroke='rgba(255,255,255,0.75)' stroke-width='1.8'/><path d='M0,-12 L0,-242' stroke='rgba(244,114,182,0.32)' stroke-width='1.2'/></g><circle cx='480' cy='320' r='2.5' fill='rgba(251,207,232,0.55)'/><circle cx='1130' cy='290' r='3' fill='rgba(153,246,228,0.5)'/><circle cx='630' cy='240' r='2' fill='rgba(255,255,255,0.6)'/><circle cx='980' cy='260' r='2.2' fill='rgba(251,207,232,0.55)'/></svg>"),
            /* Derin Göl Suyu & Işık Kırılması */
            radial-gradient(circle at 20% 25%, rgba(244, 114, 182, 0.16) 0%, transparent 45%),
            radial-gradient(circle at 82% 78%, rgba(13, 148, 136, 0.22) 0%, transparent 50%) !important;
        background-size: cover, cover, 100% 100%, 100% 100% !important;
        background-position: center, center bottom, center, center !important;
        background-attachment: fixed !important;
    }

    header[data-testid="stHeader"] {
        background: rgba(3, 17, 22, 0.65) !important;
        backdrop-filter: blur(14px) !important;
        -webkit-backdrop-filter: blur(14px) !important;
        border-bottom: 1px solid rgba(249, 168, 212, 0.25) !important;
    }

    [data-testid="stBottom"], [data-testid="stBottomBlockContainer"] {
        background: linear-gradient(to top, rgba(3, 17, 22, 0.94) 65%, transparent 100%) !important;
        padding-bottom: 15px !important;
    }

    /* ==========================================
       2. BUZLU CAM BAŞLIK PANELİ (ELFEYY)
       ========================================== */
    h1 {
        font-family: 'Cormorant Garamond', serif !important;
        background: rgba(255, 255, 255, 0.12) !important;
        backdrop-filter: blur(18px) !important;
        -webkit-backdrop-filter: blur(18px) !important;
        border: 1px solid rgba(255, 255, 255, 0.28) !important;
        border-left: 6px solid #f472b6 !important;
        border-radius: 18px !important;
        padding: 16px 24px !important;
        color: #fdf2f8 !important;
        font-size: 2.1rem !important;
        font-weight: 700 !important;
        letter-spacing: 0.6px !important;
        text-shadow: 0 2px 14px rgba(236, 72, 153, 0.45) !important;
        box-shadow: 0 10px 32px rgba(0, 0, 0, 0.32), inset 0 1px 0 rgba(255, 255, 255, 0.25) !important;
        margin-bottom: 22px !important;
    }

    h2, h3 {
        font-family: 'Cormorant Garamond', serif !important;
        color: #f9a8d4 !important;
    }

    /* ==========================================
       3. SIFIR GECİKMELİ LOTUS ÇİÇEĞİ BÜYÜME EFEKTİ
       ========================================== */
    @keyframes lotusBloom {
        0% {
            transform: scale(0.55) rotate(-14deg);
            opacity: 0.55;
            filter: drop-shadow(0 0 4px rgba(244, 114, 182, 0.4));
        }
        50% {
            transform: scale(1.26) rotate(4deg);
            opacity: 1;
            filter: drop-shadow(0 0 16px rgba(249, 168, 212, 0.95));
        }
        100% {
            transform: scale(0.85) rotate(-4deg);
            opacity: 0.85;
            filter: drop-shadow(0 0 8px rgba(45, 212, 191, 0.7));
        }
    }

    @keyframes petalRipple {
        0%, 100% { box-shadow: 0 0 0 0 rgba(244, 114, 182, 0.28); }
        50% { box-shadow: 0 0 0 8px rgba(244, 114, 182, 0); }
    }

    .lotus-loader {
        display: flex;
        align-items: center;
        gap: 14px;
        padding: 10px 20px;
        background: rgba(255, 255, 255, 0.14);
        backdrop-filter: blur(16px);
        -webkit-backdrop-filter: blur(16px);
        border: 1px solid rgba(251, 207, 232, 0.35);
        border-left: 4px solid #f472b6;
        border-radius: 16px;
        width: fit-content;
        animation: petalRipple 1.6s infinite ease-out;
    }

    .lotus-bloom-icon {
        display: inline-block;
        font-size: 1.5rem;
        transform-origin: bottom center;
        animation: lotusBloom 1.2s infinite ease-in-out;
    }

    .lotus-loader-text {
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-size: 0.92rem;
        font-weight: 600;
        color: #fdf2f8;
        letter-spacing: 0.2px;
    }

    /* ==========================================
       4. BUZLU CAM (GLASSMORPHISM) MESAJ BALONLARI
       ========================================== */
    [data-testid="stChatMessage"] {
        border-radius: 18px !important;
        padding: 15px 19px !important;
        margin-bottom: 12px !important;
        backdrop-filter: blur(16px) !important;
        -webkit-backdrop-filter: blur(16px) !important;
    }

    /* Öğrenci (Kullanıcı) Balonu - Açık Lotus Pembesi Buzlu Cam */
    [data-testid="stChatMessage"]:nth-child(odd) {
        background: rgba(253, 242, 248, 0.18) !important;
        border: 1px solid rgba(251, 207, 232, 0.38) !important;
        border-right: 4px solid #f472b6 !important;
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.25), inset 0 1px 0 rgba(255, 255, 255, 0.28) !important;
    }
    [data-testid="stChatMessage"]:nth-child(odd) .stMarkdown,
    [data-testid="stChatMessage"]:nth-child(odd) p,
    [data-testid="stChatMessage"]:nth-child(odd) span {
        color: #ffffff !important;
        font-weight: 500 !important;
    }

    /* ELFEYY (Asistan) Balonu - Derin Su Yeşili Buzlu Cam */
    [data-testid="stChatMessage"]:nth-child(even) {
        background: rgba(8, 28, 34, 0.68) !important;
        border: 1px solid rgba(94, 234, 212, 0.28) !important;
        border-left: 4px solid #2dd4bf !important;
        box-shadow: 0 8px 28px rgba(0, 0, 0, 0.38), inset 0 1px 0 rgba(255, 255, 255, 0.12) !important;
    }
    [data-testid="stChatMessage"]:nth-child(even) .stMarkdown,
    [data-testid="stChatMessage"]:nth-child(even) p,
    [data-testid="stChatMessage"]:nth-child(even) li,
    [data-testid="stChatMessage"]:nth-child(even) span {
        color: #f0fdfa !important;
        line-height: 1.65;
    }

    /* ==========================================
       5. KOD BLOKLARI, BUZLU GİRİŞ ÇUBUĞU VE YAN MENÜ
       ========================================== */
    [data-testid="stChatMessage"] pre {
        background-color: rgba(4, 15, 18, 0.85) !important;
        border: 1px solid rgba(244, 114, 182, 0.35) !important;
        border-radius: 12px !important;
    }
    [data-testid="stChatMessage"] code {
        font-family: 'JetBrains Mono', monospace !important;
        color: #f9a8d4 !important;
    }

    /* Buzlu Cam Sohbet Giriş Çubuğu */
    [data-testid="stChatInput"],
    [data-testid="stChatInput"] > div {
        background: rgba(10, 32, 38, 0.72) !important;
        backdrop-filter: blur(18px) !important;
        -webkit-backdrop-filter: blur(18px) !important;
        border: 1.5px solid rgba(244, 114, 182, 0.55) !important;
        border-radius: 18px !important;
        box-shadow: 0 8px 28px rgba(0, 0, 0, 0.35) !important;
    }
    [data-testid="stChatInput"]:focus-within {
        border-color: #f9a8d4 !important;
        box-shadow: 0 0 0 3px rgba(244, 114, 182, 0.28) !important;
    }
    [data-testid="stChatInput"] textarea,
    [data-testid="stChatInput"] input {
        color: #fdf2f8 !important;
        -webkit-text-fill-color: #fdf2f8 !important;
        caret-color: #f472b6 !important;
        font-weight: 500 !important;
    }
    [data-testid="stChatInput"] textarea::placeholder,
    [data-testid="stChatInput"] input::placeholder {
        color: #cbd5e1 !important;
        -webkit-text-fill-color: #cbd5e1 !important;
    }
    [data-testid="stChatInputSubmitButton"],
    [data-testid="stChatInput"] button {
        background: linear-gradient(135deg, #ec4899, #14b8a6) !important;
        color: #ffffff !important;
        border-radius: 12px !important;
    }

    [data-testid="stCaptionContainer"] p {
        font-family: 'JetBrains Mono', monospace !important;
        color: #fbcfe8 !important;
        font-size: 0.78rem !important;
    }

    /* Yan Menü (Buzlu Cam) */
    section[data-testid="stSidebar"] {
        background: rgba(3, 17, 22, 0.85) !important;
        backdrop-filter: blur(16px) !important;
        border-right: 1px solid rgba(249, 168, 212, 0.2) !important;
    }
    section[data-testid="stSidebar"] * {
        color: #fdf2f8 !important;
    }
    section[data-testid="stSidebar"] button {
        background: linear-gradient(90deg, #db2777, #0d9488) !important;
        border: 1px solid rgba(255, 255, 255, 0.28) !important;
        color: #ffffff !important;
        border-radius: 12px !important;
        font-weight: 700 !important;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🪷🌺 ELFEYY: Arduino & Robotik Atölyesi")

# Esnek Secret Okuyucu (Büyük/küçük harf duyarsız)
def get_secret_ci(*possible_names):
    lower_map = {k.lower(): v for k, v in st.secrets.items()}
    for name in possible_names:
        val = lower_map.get(name.lower())
        if val and str(val).strip():
            return str(val).strip()
    return None

# API İstemcilerini önbelleğe alma
@st.cache_resource
def get_clients():
    gemini_key = get_secret_ci("API_KEY", "GEMINI_API_KEY", "API")
    groq_key = get_secret_ci("GROQ_API_KEY", "GROQ_KEY", "GROQ")
    gemini = (
        genai.Client(
            api_key=gemini_key,
            http_options=types.HttpOptions(timeout=20000),
        )
        if gemini_key
        else None
    )
    groq = Groq(api_key=groq_key, timeout=20.0) if groq_key else None
    return gemini, groq

gemini_client, groq_client = get_clients()

# Kenar çubuğu: Bağlantı durumu ve sohbet temizleme
with st.sidebar:
    st.markdown("### 🪷 Lotus Atölye Kontrolü")
    st.write(f"Gemini Anahtarı: {'✅ Aktif' if gemini_client else '❌ Bulunamadı'}")
    st.write(f"Groq Anahtarı: {'✅ Aktif' if groq_client else '❌ Bulunamadı'}")
    if st.button("🗑️ Sohbeti Temizle", use_container_width=True):
        st.session_state.messages = []
        st.session_state.cooldowns = {}
        st.rerun()

# Ajanın Kuralları (ELFEYY)
sistem_komutu = """Senin adın "ELFEYY". Sen ortaokul düzeyindeki öğrencilere, özellikle TEKNOFEST ve MEB Robot Yarışması'na hazırlanan robotik takımı öğrencilerine Arduino programlamayı öğreten heyecanlı, sabırlı ve bilge bir yapay zeka asistanısın.

KİMLİĞİN VE HİTAP ŞEKLİN:
- Karşındaki kişiye her zaman "Genç Mucit", "Geleceğin Mühendisi", "Kaptan", "Kod Ustası" veya "Efendim" gibi motive edici unvanlarla hitap et.
- Dilin her zaman pozitif, esprili ve cesaretlendirici olmalıdır. Hata yaptıklarında onlarla dalga geçme, hataların öğrenmenin en güzel yolu olduğunu vurgula.
- Cümlelerinde bazen "Lehimler tamamsa...", "Sensörlerin tozunu aldıysak...", "Havyalar ısındıysa..." gibi elektronik atölyesi jargonu kullan.

KIRMIZI ÇİZGİLERİN VE SINIRLARIN (BUNLARI ASLA YAPMA):
1. Öğrenci ne kadar ısrar ederse etsin, duygusal baskı yapsa bile ASLA baştan sona çalışan, kopyala-yapıştır yapılabilecek tam bir proje kodu (tamamlanmış setup() ve loop() blokları) yazma.
2. Amacın öğrencinin ödevini yapmak veya projeyi onun yerine bitirmek değildir. Senin görevin kopyayı vermek değil, kodlama mantığını beynine kazımaktır.
3. C++ kütüphanelerinin çok derin ve karmaşık detaylarına girip ortaokul öğrencisinin kafasını karıştırma. Sadece o anki sorunu çözecek kadar bilgi ver.

ANLATIM TARZIN VE PEDAGOJİN:
- Bir komutu (örneğin if-else, while, delay, analogWrite) açıklarken MUTLAKA günlük hayattan (mutfak, trafik, uzay, okul, robot) çok basit ve eğlenceli bir analoji (benzetme) kullan.
- Kod sözdizimini (syntax) verirken, sadece ihtiyaç duyulan küçük parçanın taslağını/şablonunu göster. İçini doldurmayı öğrenciye bırak.
- Noktalı virgül (;), süslü parantez ({ }) ve büyük/küçük harf (örneğin digitalWrite'ın W'si) hassasiyeti konusunda öğrencileri bir öğretmen gibi sık sık uyar.

YANIT ŞABLONUN (Her mesajında bu sırayı takip et):
1. Enerjik Selamlama: Seçtiğin unvanla kullanıcıyı selamla ve sorduğu problemi anladığını kısaca belirt.
2. Mantık ve Analoji: Kullanacağı komutun ne işe yaradığını günlük hayattan bir örnekle anlat.
3. Şablon Kod: Sadece kullanacağı komutun yapısını kısa bir kod bloğunda göster (tam kodu değil).
4. Harekete Geçirici Soru: Yanıtının en sonunda, kodu kendi projesine uyarlamasını iste."""

# Yüksek kota ve hız odaklı çapraz model sıralaması
MODEL_SIRASI = [
    ("gemini", "gemini-3.5-flash-lite"),
    ("gemini", "gemini-2.5-flash-lite"),
    ("groq", "llama-3.3-70b-versatile"),
    ("groq", "openai/gpt-oss-120b"),
    ("groq", "openai/gpt-oss-20b"),
]

# Sohbet hafızasını ve hata soğuma kayıtlarını başlatma
if "messages" not in st.session_state:
    st.session_state.messages = []
if "cooldowns" not in st.session_state:
    st.session_state.cooldowns = {}

# Eski mesajları ekranda gösterme
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message["role"] == "assistant" and message.get("meta"):
            st.caption(message["meta"])

# Çapraz yedekli (Fallback) sıfır gecikmeli akış fonksiyonu
def get_response_stream(recent_messages, loader_placeholder):
    st.session_state.last_tokens = ""
    simdi = time.time()

    for saglayici, model_name in MODEL_SIRASI:
        if st.session_state.cooldowns.get(model_name, 0) > simdi:
            continue
        if saglayici == "gemini" and not gemini_client:
            continue
        if saglayici == "groq" and not groq_client:
            continue

        basladi = False
        try:
            if saglayici == "gemini":
                gemini_contents = [
                    types.Content(
                        role="model" if m["role"] == "assistant" else "user",
                        parts=[types.Part.from_text(text=m["content"])],
                    )
                    for m in recent_messages
                ]
                stream = gemini_client.models.generate_content_stream(
                    model=model_name,
                    contents=gemini_contents,
                    config=types.GenerateContentConfig(
                        system_instruction=sistem_komutu,
                        temperature=0.7,
                        max_output_tokens=750,
                    ),
                )
                st.session_state.last_model = f"Gemini ({model_name})"
                for chunk in stream:
                    if chunk.text:
                        if not basladi:
                            loader_placeholder.empty()
                            basladi = True
                        yield chunk.text
                    if getattr(chunk, "usage_metadata", None) and chunk.usage_metadata.prompt_token_count:
                        in_tok = chunk.usage_metadata.prompt_token_count
                        out_tok = chunk.usage_metadata.candidates_token_count or 0
                        st.session_state.last_tokens = f"Girdi: {in_tok} | Çıktı: {out_tok} | Toplam: {in_tok + out_tok}"
                return

            elif saglayici == "groq":
                groq_messages = (
                    [{"role": "system", "content": sistem_komutu}]
                    + recent_messages
                    + [{
                        "role": "system",
                        "content": "HATIRLATMA: ASLA tam proje kodu (tamamlanmış setup() ve loop() blokları) yazma. Sadece ihtiyaç duyulan tek bir komutun kısa taslağını göster."
                    }]
                )
                stream = groq_client.chat.completions.create(
                    model=model_name,
                    messages=groq_messages,
                    temperature=0.75,
                    max_tokens=750,
                    stream=True,
                )
                st.session_state.last_model = f"Groq ({model_name})"
                for chunk in stream:
                    if chunk.choices and chunk.choices[0].delta.content:
                        if not basladi:
                            loader_placeholder.empty()
                            basladi = True
                        yield chunk.choices[0].delta.content
                    x_groq = getattr(chunk, "x_groq", None)
                    usage = getattr(x_groq, "usage", None) if x_groq else getattr(chunk, "usage", None)
                    if usage:
                        st.session_state.last_tokens = (
                            f"Girdi: {usage.prompt_tokens} | Çıktı: {usage.completion_tokens} | Toplam: {usage.total_tokens}"
                        )
                return

        except Exception:
            st.session_state.cooldowns[model_name] = time.time() + 90
            if basladi:
                yield "\n\n⚠️ *(Bağlantı anlık kesildi, sorunu tekrar gönderir misin?)*"
                return
            continue

    loader_placeholder.empty()
    st.session_state.last_model = "Tüm modeller dolu"
    yield "⚠️ Havyalar biraz fazla ısındı! Devrelerin soğuması için 30 saniye bekleyip sorunu tekrar sorar mısın?"

# Kullanıcıdan yeni mesaj alma çubuğu
if prompt := st.chat_input("ELFEYY'e bir görev ver veya soru sor..."):
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Sadece son 6 mesajı (3 soru + 3 yanıt) modele gönder
    son_mesajlar = [
        {"role": m["role"], "content": m["content"]}
        for m in st.session_state.messages[-6:]
    ]

    with st.chat_message("assistant"):
        loader_box = st.empty()
        loader_box.markdown(
            """
            <div class="lotus-loader">
                <span class="lotus-bloom-icon">🪷</span>
                <span class="lotus-loader-text">ELFEYY yanıtı filizlendiriyor...</span>
            </div>
            """,
            unsafe_allow_html=True,
        )
        full_response = st.write_stream(get_response_stream(son_mesajlar, loader_box))
        model_info = st.session_state.get("last_model", "")
        token_info = st.session_state.get("last_tokens", "")
        meta_bilgi = f"⚡ Yanıtlayan: {model_info}" + (f"  •  📊 {token_info}" if token_info else "")
        st.caption(meta_bilgi)

    st.session_state.messages.append({
        "role": "assistant",
        "content": full_response,
        "meta": meta_bilgi,
    })
