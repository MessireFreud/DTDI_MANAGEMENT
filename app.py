import time
import html
import streamlit as st
from main_freud import ask

# Configuration page
st.set_page_config(
    page_title="SIOU - Orientation Administrative",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="expanded"
)

if "messages" not in st.session_state:
    st.session_state.messages = []

def add_message(role: str, content: str) -> None:
    st.session_state.messages.append({"role": role, "content": content})

def stream_response(text: str):
    for word in text.split(" "):
        yield word + " "
        time.sleep(0.02)


def render_message(role: str, content: str) -> None:
    safe_content = html.escape(content).replace("\n", "<br>")
    if role == "user":
        st.markdown(
            f'<div class="user-message"><div class="msg-label">Votre demande</div>{safe_content}</div>',
            unsafe_allow_html=True,
        )
        return

    st.markdown(
        f'<div class="assistant-message"><div class="msg-label">SIOU</div>{safe_content}</div>',
        unsafe_allow_html=True,
    )

# Interface administrative
st.markdown("""
    <link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@300;400;500;600;700&family=Source+Serif+4:wght@500;600&display=swap" rel="stylesheet">
    <style>
        :root {
            --gov-blue-900: #082c4f;
            --gov-blue-700: #104a7f;
            --gov-blue-500: #1d6fb8;
            --gov-gold: #d4a017;
            --gov-ink: #17222e;
            --gov-muted: #607284;
            --gov-surface: #ffffff;
            --gov-surface-soft: #f4f8fb;
            --gov-line: #d9e3ec;
        }

        html, body, [class*="css"] {
            font-family: 'IBM Plex Sans', sans-serif;
            color: var(--gov-ink);
            background:
                radial-gradient(circle at 10% 20%, rgba(29, 111, 184, 0.08) 0, transparent 32%),
                radial-gradient(circle at 90% 0%, rgba(212, 160, 23, 0.10) 0, transparent 26%),
                linear-gradient(165deg, #f8fbfe 0%, #eef4f9 45%, #f7fafc 100%);
        }

        .main {
            background: transparent;
            animation: fadeUp 0.45s ease-out;
        }

        @keyframes fadeUp {
            from {
                opacity: 0;
                transform: translateY(12px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        .hero {
            border: 1px solid var(--gov-line);
            border-radius: 16px;
            padding: 1.4rem 1.5rem;
            margin-bottom: 1.1rem;
            background:
                linear-gradient(110deg, rgba(8, 44, 79, 0.96) 0%, rgba(16, 74, 127, 0.95) 64%, rgba(29, 111, 184, 0.92) 100%);
            color: #ffffff;
            box-shadow: 0 10px 30px rgba(8, 44, 79, 0.18);
        }

        .hero h1 {
            font-family: 'Source Serif 4', serif;
            color: white;
            letter-spacing: 0.2px;
            font-size: clamp(1.6rem, 2.4vw, 2.2rem);
            margin-bottom: 0.4rem;
        }

        .hero .subtitle {
            color: rgba(255, 255, 255, 0.95);
            max-width: 980px;
            font-size: 0.95rem;
            line-height: 1.5;
        }

        .hero .badge {
            display: inline-block;
            margin-bottom: 0.75rem;
            border: 1px solid rgba(255, 255, 255, 0.34);
            border-radius: 999px;
            padding: 0.24rem 0.74rem;
            font-size: 0.75rem;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            color: rgba(255, 255, 255, 0.88);
            background: rgba(255, 255, 255, 0.08);
        }

        .mission-row {
            display: grid;
            grid-template-columns: repeat(3, minmax(0, 1fr));
            gap: 0.9rem;
            margin-bottom: 1.2rem;
            animation: fadeUp 0.55s ease-out;
        }

        .mission-card {
            border: 1px solid var(--gov-line);
            border-radius: 12px;
            background: var(--gov-surface);
            padding: 0.95rem 1rem;
            box-shadow: 0 6px 16px rgba(16, 74, 127, 0.08);
        }

        .mission-card h4 {
            color: var(--gov-blue-900);
            font-size: 0.95rem;
            margin: 0 0 0.35rem 0;
            font-weight: 600;
        }

        .mission-card p {
            color: var(--gov-muted);
            font-size: 0.86rem;
            line-height: 1.45;
            margin: 0;
        }

        .messages-container {
            max-width: 980px;
            margin: 0 auto;
            padding: 0.4rem 0.2rem;
        }

        .user-message {
            margin: 0.65rem 0 0.65rem auto;
            max-width: min(86ch, 100%);
            border-radius: 12px;
            padding: 0.86rem 0.95rem;
            border: 1px solid #bfdaef;
            background: linear-gradient(160deg, #e8f3fb 0%, #dcecf9 100%);
            color: #0d2f4f;
            box-shadow: 0 4px 12px rgba(16, 74, 127, 0.09);
        }

        .assistant-message {
            margin: 0.65rem auto 0.65rem 0;
            max-width: min(92ch, 100%);
            border-radius: 12px;
            padding: 0.9rem 1rem;
            border: 1px solid #d4dfe8;
            background: linear-gradient(170deg, #ffffff 0%, #f6f9fc 100%);
            color: var(--gov-ink);
            box-shadow: 0 4px 12px rgba(16, 74, 127, 0.08);
            line-height: 1.55;
        }

        .msg-label {
            font-size: 0.73rem;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            margin-bottom: 0.36rem;
            font-weight: 600;
            color: var(--gov-blue-700);
        }

        .input-section {
            max-width: 980px;
            margin: 1.15rem auto 0.35rem auto;
            padding: 0.8rem;
            border: 1px solid var(--gov-line);
            border-radius: 12px;
            background: var(--gov-surface);
        }

        .empty-state {
            text-align: center;
            padding: 2rem 1.2rem;
            border-radius: 12px;
            border: 1px dashed #b9c9d8;
            background: linear-gradient(180deg, #fcfdff 0%, #f3f8fc 100%);
        }

        .empty-state h2 {
            color: var(--gov-blue-900);
            font-size: clamp(1.2rem, 2vw, 1.5rem);
            margin-bottom: 0.4rem;
            font-family: 'Source Serif 4', serif;
        }

        .empty-state p {
            color: var(--gov-muted);
            margin-bottom: 0.6rem;
        }

        .suggestions {
            display: flex;
            flex-wrap: wrap;
            gap: 0.5rem;
            justify-content: center;
            margin-top: 0.9rem;
        }

        .suggestion-pill {
            border: 1px solid #c7d8e6;
            border-radius: 999px;
            background: #ffffff;
            color: var(--gov-blue-700);
            padding: 0.32rem 0.72rem;
            font-size: 0.78rem;
        }

        section[data-testid="stSidebar"] {
            border-right: 1px solid #d8e3ed;
            background: linear-gradient(180deg, #f8fbff 0%, #f2f7fb 100%);
        }

        .sidebar-note {
            border-left: 3px solid var(--gov-gold);
            background: #ffffff;
            padding: 0.65rem 0.7rem;
            border-radius: 8px;
            color: #3f5365;
            font-size: 0.85rem;
        }

        .stButton > button {
            border-radius: 8px;
            border: 1px solid #9cb6cc;
            color: #0f355a;
            background: #ffffff;
            font-weight: 600;
            transition: all 0.2s ease;
        }

        .stButton > button:hover {
            border-color: #5a88af;
            color: #0d2f4f;
            background: #f0f7fd;
        }

        .footer {
            text-align: center;
            margin-top: 2.2rem;
            padding: 1.2rem 0.7rem;
            color: #506273;
            font-size: 0.78rem;
        }

        .footer a {
            color: #145692;
            text-decoration: none;
            font-weight: 600;
        }

        /* Responsive */
        @media (max-width: 920px) {
            .mission-row {
                grid-template-columns: 1fr;
            }

            .messages-container {
                padding: 0;
            }

            .hero {
                padding: 1rem;
            }
        }

        @media (max-width: 640px) {
            .main {
                padding-left: 0.25rem;
                padding-right: 0.25rem;
            }

            .input-section {
                padding: 0.55rem;
            }
        }
    </style>
""", unsafe_allow_html=True)

# En-tete institutionnel
st.markdown("""
    <div class="hero">
        <div class="badge">SIOU • Orientation en amont</div>
        <h1>Système Intelligent d'Orientation des Usagers</h1>
        <p class="subtitle">Service d'orientation administrative pour citoyens, entreprises et agents publics : identification de la bonne direction, clarification des procédures et information sur les activités du ministère.</p>
    </div>
""", unsafe_allow_html=True)

st.markdown("""
    <div class="mission-row">
        <div class="mission-card">
            <h4>Orientation des usagers</h4>
            <p>Vous guider vers la direction compétente avant toute démarche sur le Portail National des Services Publics.</p>
        </div>
        <div class="mission-card">
            <h4>Informations officielles</h4>
            <p>Réponses fondées en priorité sur les documents et directives officielles du ministère.</p>
        </div>
        <div class="mission-card">
            <h4>Assistance claire et accessible</h4>
            <p>Explications structurées, langage compréhensible et indications concrètes pour avancer efficacement.</p>
        </div>
    </div>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("### Administration")
    
    if st.button("Nouvelle conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
    
    st.markdown("---")
    st.markdown("### Champ d'action")
    st.markdown("""
    - Organisation des directions (Digitalisation, Numérique), agences (ASIN, ANIP) et sociétés (SBIN)
    - Orientation sur les procédures et interlocuteurs
    - Accompagnement des demandes administratives numériques
    """)
    st.markdown("""
    <div class="sidebar-note">
        Cet assistant complète les services du portail national en vous aidant à préparer votre démarche.
    </div>
    """, unsafe_allow_html=True)

# Messages display
if len(st.session_state.messages) > 0:
    st.markdown('<div class="messages-container">', unsafe_allow_html=True)
    for msg in st.session_state.messages:
        render_message(msg["role"], msg["content"])
    st.markdown('</div>', unsafe_allow_html=True)
else:
    st.markdown("""
        <div class="empty-state">
            <h2>Bienvenue sur SIOU</h2>
            <p>Exposez votre besoin administratif et recevez une orientation claire vers la direction compétente.</p>
            <p>Précisez votre profil (citoyen, entreprise, agent public) pour une réponse plus ciblée.</p>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown('<div class="suggestions">', unsafe_allow_html=True)
    suggestions = [
        "Je veux digitaliser un service public, vers qui me tourner ?",
        "Comment contacter la direction du Numérique ?",
        "Je suis une entreprise, quelle structure du ministère peut m'accompagner ?",
        "Quelle différence entre orientation SIOU et portail national ?"
    ]
    for suggestion in suggestions:
        st.markdown(f'<span class="suggestion-pill">{suggestion}</span>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# Input Section
st.markdown('<div class="input-section">', unsafe_allow_html=True)
prompt = st.chat_input("Décrivez votre demande administrative (ex : Je veux savoir quel service contacter pour...) ")
st.markdown('</div>', unsafe_allow_html=True)

if prompt:
    add_message("user", prompt)
    render_message("user", prompt)

    with st.spinner("Analyse de votre demande en cours..."):
        try:
            response = ask(prompt)
            response_text = response if isinstance(response, str) else ""
            streamed_response = st.write_stream(stream_response(response_text))
        except Exception as e:
            response_text = "Une erreur technique est survenue. Veuillez reformuler votre demande ou réessayer dans un instant."
            streamed_response = response_text

    if isinstance(streamed_response, list):
        streamed_response = "".join(str(part) for part in streamed_response)
    elif streamed_response is None:
        streamed_response = response_text
    elif not isinstance(streamed_response, str):
        streamed_response = str(streamed_response)

    add_message("assistant", streamed_response)
    st.rerun()

# Footer
st.markdown("""
    <div class="footer">
        <p>Plateforme d'assistance conversationnelle SIOU • Ministère de la Transformation Digitale et de l'Innovation</p>
        <p style="margin-top: 0.35rem; font-size: 0.74rem;">Conçu pour l'orientation en amont des démarches publiques dans le cadre du projet SIOU-MTDI.</p>
    </div>
""", unsafe_allow_html=True)
