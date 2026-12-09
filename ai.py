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
       1. FOTOGERÇEKÇİ DERİN GÖLET & LOTUS ÇİÇEĞİ ARKA PLANI
       ========================================== */
    .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
        font-family: 'Plus Jakarta Sans', sans-serif !important;
        background-color: #020c10 !important;
        background-image: 
            /* Üstten Suya Süzülen Yumuşak Ay/Güneş Işığı Hüzmesi */
            radial-gradient(ellipse 60% 42% at 50% 8%, rgba(255, 241, 242, 0.24) 0%, rgba(45, 212, 191, 0.09) 45%, transparent 80%),
            /* Çok Katmanlı 15 Yapraklı Gerçekçi Lotus, Damarlı Nilüfer Yaprakları, Su Yansıması & Çiğ Damlaları */
            url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1600 1000' fill='none'><defs><radialGradient id='pondDepth' cx='50%' cy='52%' r='68%'><stop offset='0%' stop-color='%230e444f' stop-opacity='0.78'/><stop offset='48%' stop-color='%23052229' stop-opacity='0.90'/><stop offset='100%' stop-color='%23020a0d' stop-opacity='1'/></radialGradient><radialGradient id='lotusHalo' cx='50%' cy='50%' r='50%'><stop offset='0%' stop-color='%23ffe4e6' stop-opacity='0.58'/><stop offset='38%' stop-color='%23f472b6' stop-opacity='0.24'/><stop offset='72%' stop-color='%2314b8a6' stop-opacity='0.08'/><stop offset='100%' stop-color='%23020c10' stop-opacity='0'/></radialGradient><radialGradient id='padGradMain' cx='42%' cy='35%' r='65%'><stop offset='0%' stop-color='%2310b981' stop-opacity='0.52'/><stop offset='52%' stop-color='%23047857' stop-opacity='0.68'/><stop offset='88%' stop-color='%23064e3b' stop-opacity='0.82'/><stop offset='100%' stop-color='%23022c22' stop-opacity='0.9'/></radialGradient><radialGradient id='padGradBack' cx='50%' cy='40%' r='60%'><stop offset='0%' stop-color='%23059669' stop-opacity='0.36'/><stop offset='70%' stop-color='%23064e3b' stop-opacity='0.62'/><stop offset='100%' stop-color='%23022c22' stop-opacity='0.82'/></radialGradient><linearGradient id='petalDeep' x1='50%' y1='0%' x2='50%' y2='100%'><stop offset='0%' stop-color='%23fbcfe8' stop-opacity='0.86'/><stop offset='45%' stop-color='%23db2777' stop-opacity='0.78'/><stop offset='100%' stop-color='%23831843' stop-opacity='0.92'/></linearGradient><linearGradient id='petalMid' x1='50%' y1='0%' x2='50%' y2='100%'><stop offset='0%' stop-color='%23ffffff' stop-opacity='0.94'/><stop offset='42%' stop-color='%23f9a8d4' stop-opacity='0.86'/><stop offset='100%' stop-color='%23be185d' stop-opacity='0.9'/></linearGradient><linearGradient id='petalCore' x1='50%' y1='0%' x2='50%' y2='100%'><stop offset='0%' stop-color='%23ffffff' stop-opacity='0.99'/><stop offset='60%' stop-color='%23fce7f3' stop-opacity='0.93'/><stop offset='100%' stop-color='%23db2777' stop-opacity='0.9'/></linearGradient><radialGradient id='stamenGlow' cx='50%' cy='50%' r='50%'><stop offset='0%' stop-color='%23fef9c3' stop-opacity='1'/><stop offset='50%' stop-color='%23f59e0b' stop-opacity='0.9'/><stop offset='100%' stop-color='%23b45309' stop-opacity='0'/></radialGradient><filter id='softBlur' x='-20%' y='-20%' width='140%' height='140%'><feGaussianBlur stdDeviation='14'/></filter></defs><rect width='1600' height='1000' fill='url(%23pondDepth)'/><ellipse cx='800' cy='625' rx='660' ry='138' stroke='rgba(153,246,228,0.12)' stroke-width='2'/><ellipse cx='800' cy='625' rx='510' ry='102' stroke='rgba(251,207,232,0.16)' stroke-width='1.6'/><ellipse cx='800' cy='625' rx='360' ry='68' stroke='rgba(255,255,255,0.18)' stroke-width='1.3'/><g opacity='0.82'><path d='M90,745 C90,678 265,652 385,690 L318,738 L412,734 C400,798 225,822 90,745 Z' fill='url(%23padGradBack)' stroke='rgba(52,211,153,0.28)' stroke-width='1.5'/><circle cx='235' cy='724' r='5' fill='rgba(255,255,255,0.62)'/><circle cx='275' cy='758' r='3.2' fill='rgba(255,255,255,0.48)'/><path d='M1510,728 C1510,660 1330,636 1205,676 L1275,725 L1180,722 C1192,788 1370,812 1510,728 Z' fill='url(%23padGradBack)' stroke='rgba(52,211,153,0.28)' stroke-width='1.5'/><circle cx='1355' cy='712' r='4.5' fill='rgba(255,255,255,0.58)'/><ellipse cx='800' cy='634' rx='315' ry='64' fill='rgba(1,8,10,0.65)' filter='url(%23softBlur)'/><path d='M485,612 C485,532 665,504 800,510 C935,504 1115,532 1115,612 C1115,688 960,722 800,722 C640,722 485,688 485,612 Z' fill='url(%23padGradMain)' stroke='rgba(110,231,183,0.48)' stroke-width='2.2'/><path d='M800,612 L525,582 M800,612 L592,672 M800,612 L712,708 M800,612 L800,715 M800,612 L888,708 M800,612 L1008,672 M800,612 L1075,582' stroke='rgba(167,243,208,0.22)' stroke-width='1.4'/><circle cx='595' cy='626' r='5.8' fill='rgba(255,255,255,0.72)'/><circle cx='612' cy='644' r='3.2' fill='rgba(255,255,255,0.55)'/><circle cx='1012' cy='618' r='5.2' fill='rgba(255,255,255,0.68)'/><circle cx='948' cy='666' r='3.6' fill='rgba(255,255,255,0.54)'/></g><circle cx='800' cy='485' r='370' fill='url(%23lotusHalo)'/><g transform='translate(800,636) scale(1.04,-0.45)' opacity='0.28' filter='url(%23softBlur)'><path d='M0,0 C-135,-12 -255,-62 -295,-138 C-185,-122 -75,-62 0,0 Z' fill='%23f472b6'/><path d='M0,0 C135,-12 255,-62 295,-138 C185,-122 75,-62 0,0 Z' fill='%23f472b6'/><path d='M0,0 C-65,-95 -70,-205 0,-285 C70,-205 65,-95 0,0 Z' fill='%23ffffff'/></g><g transform='translate(800,598)'><path d='M0,4 C-148,-4 -268,-48 -308,-118 C-195,-110 -82,-58 0,4 Z' fill='url(%23petalDeep)' stroke='rgba(255,255,255,0.34)' stroke-width='1.4'/><path d='M0,4 C148,-4 268,-48 308,-118 C195,-110 82,-58 0,4 Z' fill='url(%23petalDeep)' stroke='rgba(255,255,255,0.34)' stroke-width='1.4'/><path d='M0,2 C-132,-26 -225,-98 -242,-182 C-148,-150 -62,-76 0,2 Z' fill='url(%23petalDeep)' stroke='rgba(255,255,255,0.4)' stroke-width='1.5'/><path d='M0,2 C132,-26 225,-98 242,-182 C148,-150 62,-76 0,2 Z' fill='url(%23petalDeep)' stroke='rgba(255,255,255,0.4)' stroke-width='1.5'/><path d='M0,0 C-108,-48 -175,-138 -172,-225 C-92,-176 -38,-88 0,0 Z' fill='url(%23petalMid)' stroke='rgba(255,255,255,0.52)' stroke-width='1.6'/><path d='M0,0 C108,-48 175,-138 172,-225 C92,-176 38,-88 0,0 Z' fill='url(%23petalMid)' stroke='rgba(255,255,255,0.52)' stroke-width='1.6'/><path d='M0,0 C-78,-68 -118,-168 -104,-252 C-46,-192 -18,-96 0,0 Z' fill='url(%23petalMid)' stroke='rgba(255,255,255,0.58)' stroke-width='1.6'/><path d='M0,0 C78,-68 118,-168 104,-252 C46,-192 18,-96 0,0 Z' fill='url(%23petalMid)' stroke='rgba(255,255,255,0.58)' stroke-width='1.6'/><ellipse cx='0' cy='-122' rx='54' ry='26' fill='url(%23stamenGlow)'/><path d='M-48,-10 C-78,-84 -82,-182 -46,-258 C-14,-190 -8,-92 -14,2 Z' fill='url(%23petalCore)' stroke='rgba(255,255,255,0.68)' stroke-width='1.7'/><path d='M48,-10 C78,-84 82,-182 46,-258 C14,-190 8,-92 14,2 Z' fill='url(%23petalCore)' stroke='rgba(255,255,255,0.68)' stroke-width='1.7'/><path d='M0,6 C-52,-84 -56,-196 0,-282 C56,-196 52,-84 0,6 Z' fill='url(%23petalCore)' stroke='rgba(255,255,255,0.82)' stroke-width='2'/><path d='M0,-14 L0,-260 M-32,-45 L-42,-220 M32,-45 L42,-220' stroke='rgba(244,114,182,0.34)' stroke-width='1.2'/></g><circle cx='440' cy='310' r='2.8' fill='rgba(251,207,232,0.65)'/><circle cx='1165' cy='275' r='3.2' fill='rgba(153,246,228,0.58)'/><circle cx='610' cy='215' r='2.2' fill='rgba(255,255,255,0.68)'/><circle cx='995' cy='235' r='2.5' fill='rgba(251,207,232,0.62)'/><circle cx='350' cy='460' r='2' fill='rgba(255,255,255,0.45)'/><circle cx='1245' cy='445' r='2.2' fill='rgba(153,246,228,0.48)'/></svg>"),
            /* Göl Suyu Derinlik & Parıltı Geçişleri */
            radial-gradient(circle at 20% 25%, rgba(244, 114, 182, 0.16) 0%, transparent 45%),
            radial-gradient(circle at 82% 78%, rgba(13, 148, 136, 0.22) 0%, transparent 50%) !important;
        background-size: cover, cover, 100% 100%, 100% 100% !important;
        background-position: center, center bottom, center, center !important;
        background-attachment: fixed !important;
    }

    header[data-testid="stHeader"] {
        background: rgba(2, 12, 16, 0.65) !important;
        backdrop-filter: blur(14px) !important;
        -webkit-backdrop-filter: blur(14px) !important;
        border-bottom: 1px solid rgba(249, 168, 212, 0.25) !important;
    }

    [data-testid="stBottom"], [data-testid="stBottomBlockContainer"] {
        background: linear-gradient(to top, rgba(2, 12, 16, 0.94) 65%, transparent 100%) !important;
        padding-bottom: 15px !important;
    }

    /* ==========================================
       2. ÖZEL LOTUS BAŞLIK KARTI (ELFEYY BANNER)
       ========================================== */
    @keyframes floatLotus {
        0%, 100% { transform: translateY(0px) rotate(0deg); }
        50% { transform: translateY(-4px) rotate(3deg); }
    }

    .elfeyy-hero {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 16px;
        background: linear-gradient(135deg, rgba(255, 255, 255, 0.14) 0%, rgba(244, 114, 182, 0.12) 50%, rgba(13, 148, 136, 0.16) 100%);
        backdrop-filter: blur(20px);
        -webkit-backdrop-filter: blur(20px);
        border: 1px solid rgba(251, 207, 232, 0.35);
        border-left: 6px solid #f472b6;
        border-radius: 22px;
        padding: 18px 24px;
        margin-bottom: 22px;
        box-shadow: 0 12px 36px rgba(0, 0, 0, 0.38), inset 0 1px 0 rgba(255, 255, 255, 0.3);
    }

    .elfeyy-left {
        display: flex;
        align-items: center;
        gap: 16px;
    }

    .elfeyy-emblem {
        width: 54px;
        height: 54px;
        border-radius: 16px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.9rem;
        background: radial-gradient(circle, rgba(251, 207, 232, 0.35) 0%, rgba(236, 72, 153, 0.18) 100%);
        border: 1px solid rgba(255, 255, 255, 0.4);
        box-shadow: 0 0 20px rgba(244, 114, 182, 0.45);
        animation: floatLotus 3s infinite ease-in-out;
        flex-shrink: 0;
    }

    .elfeyy-title {
        font-family: 'Cormorant Garamond', serif;
        font-size: 2.35rem;
        font-weight: 700;
        letter-spacing: 3px;
        line-height: 1.05;
        background: linear-gradient(90deg, #ffffff 0%, #fbcfe8 55%, #5eead4 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        filter: drop-shadow(0 2px 10px rgba(244, 114, 182, 0.35));
    }

    .elfeyy-subtitle {
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-size: 0.88rem;
        font-weight: 600;
        color: #ccfbf1;
        letter-spacing: 0.4px;
        margin-top: 4px;
    }

    .elfeyy-badge {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.75rem;
        font-weight: 600;
        color: #fdf2f8;
        background: rgba(236, 72, 153, 0.28);
        border: 1px solid rgba(251, 207, 232, 0.45);
        padding: 6px 12px;
        border-radius: 999px;
        white-space: nowrap;
        box-shadow: 0 0 14px rgba(236, 72, 153, 0.25);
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
        background: rgba(2, 12, 16, 0.85) !important;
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

st.markdown("""
    <div class="elfeyy-hero">
        <div class="elfeyy-left">
            <div class="elfeyy-emblem">🪷</div>
            <div>
                <div class="elfeyy-title">ELFEYY</div>
                <div class="elfeyy-subtitle">Arduino &amp; Robotik Kodlama Atölyesi</div>
            </div>
        </div>
        <div class="elfeyy-badge">✨ LOTUS AI</div>
    </div>
""", unsafe_allow_html=True)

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
