import math
from datetime import datetime

import streamlit as st

st.set_page_config(
    page_title="ENGENHEIRO AI",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="expanded",
)

TEXT = {
    "Português": {
        "tagline": "ENGENHARIA DO FUTURO",
        "intro": "Uma plataforma de apoio a cálculos preliminares de engenharia.",
        "language": "Idioma / Language",
        "nav": "Navegação",
        "home": "Início",
        "calculator": "Calculadora mecânica",
        "about": "Sobre a plataforma",
        "welcome": "Bem-vindo à ENGENHEIRO AI",
        "notice": "Ferramenta de apoio. Todos os resultados devem ser verificados por um engenheiro qualificado antes de qualquer utilização real.",
        "create": "Dimensionamento preliminar de tubo",
        "description": "Calcula propriedades geométricas e uma estimativa de massa para um tubo cilíndrico oco.",
        "diameter": "Diâmetro exterior (mm)",
        "length": "Comprimento (mm)",
        "thickness": "Espessura da parede (mm)",
        "material": "Material",
        "custom_density": "Densidade personalizada (kg/m³)",
        "calculate": "CALCULAR PROJETO",
        "invalid": "Dimensões inválidas: a espessura deve ser positiva e inferior a metade do diâmetro exterior.",
        "results": "Resultados preliminares",
        "inner": "Diâmetro interior",
        "area": "Área da secção",
        "volume": "Volume do material",
        "mass": "Massa estimada",
        "density": "Densidade usada",
        "report": "Descarregar relatório",
        "about_title": "Sobre a ENGENHEIRO AI",
        "about_body": "A ENGENHEIRO AI é um projeto de apoio à aprendizagem e a estudos preliminares de engenharia. O objetivo é disponibilizar ferramentas simples e acessíveis a pessoas de diferentes países.",
        "founder": "Fundador",
        "footer": "ENGENHEIRO AI · Engenharia para todos",
        "steel": "Aço carbono",
        "stainless": "Aço inoxidável",
        "aluminium": "Alumínio",
        "copper": "Cobre",
        "pvc": "PVC",
        "report_title": "RELATÓRIO — ENGENHEIRO AI",
        "generated": "Gerado em",
    },
    "English": {
        "tagline": "ENGINEERING THE FUTURE",
        "intro": "A platform for preliminary engineering calculations.",
        "language": "Language / Idioma",
        "nav": "Navigation",
        "home": "Home",
        "calculator": "Mechanical calculator",
        "about": "About the platform",
        "welcome": "Welcome to ENGINEER AI",
        "notice": "Support tool only. All results must be checked by a qualified engineer before real-world use.",
        "create": "Preliminary pipe sizing",
        "description": "Calculates geometric properties and an estimated mass for a hollow cylindrical pipe.",
        "diameter": "Outside diameter (mm)",
        "length": "Length (mm)",
        "thickness": "Wall thickness (mm)",
        "material": "Material",
        "custom_density": "Custom density (kg/m³)",
        "calculate": "CALCULATE DESIGN",
        "invalid": "Invalid dimensions: wall thickness must be positive and less than half the outside diameter.",
        "results": "Preliminary results",
        "inner": "Inside diameter",
        "area": "Cross-sectional area",
        "volume": "Material volume",
        "mass": "Estimated mass",
        "density": "Density used",
        "report": "Download report",
        "about_title": "About ENGINEER AI",
        "about_body": "ENGINEER AI is a project supporting learning and preliminary engineering studies. Its goal is to make simple tools accessible to people in different countries.",
        "founder": "Founder",
        "steel": "Carbon steel",
        "stainless": "Stainless steel",
        "aluminium": "Aluminium",
        "copper": "Copper",
        "pvc": "PVC",
        "report_title": "REPORT — ENGINEER AI",
        "generated": "Generated on",
        "footer": "ENGINEER AI · Engineering for everyone",
    },
    "Español": {
        "tagline": "LA INGENIERÍA DEL FUTURO",
        "intro": "Una plataforma de apoyo para cálculos preliminares de ingeniería.",
        "language": "Idioma / Language",
        "nav": "Navegación",
        "home": "Inicio",
        "calculator": "Calculadora mecánica",
        "about": "Acerca de la plataforma",
        "welcome": "Bienvenido a ENGINEER AI",
        "notice": "Herramienta de apoyo. Un ingeniero cualificado debe verificar todos los resultados antes de su uso real.",
        "create": "Dimensionamiento preliminar de tubería",
        "description": "Calcula propiedades geométricas y una estimación de masa para un tubo cilíndrico hueco.",
        "diameter": "Diámetro exterior (mm)",
        "length": "Longitud (mm)",
        "thickness": "Espesor de pared (mm)",
        "material": "Material",
        "custom_density": "Densidad personalizada (kg/m³)",
        "calculate": "CALCULAR DISEÑO",
        "invalid": "Dimensiones no válidas: el espesor debe ser positivo y menor que la mitad del diámetro exterior.",
        "results": "Resultados preliminares",
        "inner": "Diámetro interior",
        "area": "Área de sección",
        "volume": "Volumen del material",
        "mass": "Masa estimada",
        "density": "Densidad utilizada",
        "report": "Descargar informe",
        "about_title": "Acerca de ENGINEER AI",
        "about_body": "ENGINEER AI es un proyecto de apoyo al aprendizaje y a estudios preliminares de ingeniería. Su objetivo es ofrecer herramientas sencillas y accesibles a personas de distintos países.",
        "founder": "Fundador",
        "steel": "Acero al carbono",
        "stainless": "Acero inoxidable",
        "aluminium": "Aluminio",
        "copper": "Cobre",
        "pvc": "PVC",
        "report_title": "INFORME — ENGINEER AI",
        "generated": "Generado el",
        "footer": "ENGINEER AI · Ingeniería para todos",
    },
    "Français": {
        "tagline": "L'INGÉNIERIE DU FUTUR",
        "intro": "Une plateforme d'aide aux calculs préliminaires en ingénierie.",
        "language": "Langue / Language",
        "nav": "Navigation",
        "home": "Accueil",
        "calculator": "Calculatrice mécanique",
        "about": "À propos de la plateforme",
        "welcome": "Bienvenue sur ENGINEER AI",
        "notice": "Outil d'assistance uniquement. Tous les résultats doivent être vérifiés par un ingénieur qualifié avant toute utilisation réelle.",
        "create": "Dimensionnement préliminaire d'un tube",
        "description": "Calcule les propriétés géométriques et une estimation de la masse d'un tube cylindrique creux.",
        "diameter": "Diamètre extérieur (mm)",
        "length": "Longueur (mm)",
        "thickness": "Épaisseur de paroi (mm)",
        "material": "Matériau",
        "custom_density": "Densité personnalisée (kg/m³)",
        "calculate": "CALCULER LE PROJET",
        "invalid": "Dimensions invalides : l'épaisseur doit être positive et inférieure à la moitié du diamètre extérieur.",
        "results": "Résultats préliminaires",
        "inner": "Diamètre intérieur",
        "area": "Aire de section",
        "volume": "Volume du matériau",
        "mass": "Masse estimée",
        "density": "Densité utilisée",
        "report": "Télécharger le rapport",
        "about_title": "À propos d'ENGINEER AI",
        "about_body": "ENGINEER AI est un projet destiné à soutenir l'apprentissage et les études préliminaires en ingénierie. Son objectif est de rendre des outils simples accessibles aux personnes de différents pays.",
        "founder": "Fondateur",
        "steel": "Acier au carbone",
        "stainless": "Acier inoxydable",
        "aluminium": "Aluminium",
        "copper": "Cuivre",
        "pvc": "PVC",
        "report_title": "RAPPORT — ENGINEER AI",
        "generated": "Généré le",
        "footer": "ENGINEER AI · L'ingénierie pour tous",
    },
}

DENSITIES = {
    "steel": 7850.0,
    "stainless": 8000.0,
    "aluminium": 2700.0,
    "copper": 8960.0,
    "pvc": 1400.0,
}

st.markdown(
    """
    <style>
    .main {background-color: #0b1220;}
    .block-container {padding-top: 2rem; padding-bottom: 3rem; max-width: 1150px;}
    .hero {padding: 1.6rem; border: 1px solid #26364f; border-radius: 18px;
           background: linear-gradient(120deg, #111e33, #172b45);}
    .hero h1 {font-size: clamp(2rem, 5vw, 3.2rem); margin-bottom: .2rem;}
    .hero p {color: #b7c8dc; font-size: 1.05rem;}
    .small-muted {color: #9fb0c5; font-size: .9rem;}
    div.stButton > button {width: 100%; font-weight: 700; min-height: 3rem;}
    </style>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    st.markdown("## ⚙️ ENGENHEIRO AI")
    language = st.selectbox("Idioma / Language", list(TEXT.keys()), index=0)
    t = TEXT[language]
    page = st.radio(
        t["nav"],
        [t["home"], t["calculator"], t["about"]],
        label_visibility="collapsed",
    )
    st.divider()
    st.caption("Global · Multilingual · Engineering")

t = TEXT[language]

def hero():
    st.markdown(
        f'<div class="hero"><h1>⚙️ ENGENHEIRO AI</h1>'
        f'<p><b>{t["tagline"]}</b><br>{t["intro"]}</p></div>',
        unsafe_allow_html=True,
    )

def calculator():
    st.subheader(t["create"])
    st.write(t["description"])
    st.info(t["notice"])

    left, right = st.columns(2)
    with left:
        diameter = st.number_input(t["diameter"], min_value=1.0, max_value=5000.0, value=60.0, step=1.0)
        length = st.number_input(t["length"], min_value=1.0, max_value=50000.0, value=1000.0, step=10.0)
    with right:
        thickness = st.number_input(t["thickness"], min_value=0.1, max_value=1000.0, value=5.0, step=0.5)
        material_keys = ["steel", "stainless", "aluminium", "copper", "pvc"]
        material_labels = [t[k] for k in material_keys]
        selected_label = st.selectbox(t["material"], material_labels)
        selected_key = material_keys[material_labels.index(selected_label)]
        density = st.number_input(t["custom_density"], min_value=1.0, max_value=30000.0, value=DENSITIES[selected_key], step=50.0)

    if st.button(t["calculate"], type="primary"):
        inner = diameter - 2 * thickness
        if thickness <= 0 or inner <= 0:
            st.error(t["invalid"])
            return

        outer_radius_m = diameter / 2000.0
        inner_radius_m = inner / 2000.0
        length_m = length / 1000.0
        area_m2 = math.pi * (outer_radius_m**2 - inner_radius_m**2)
        volume_m3 = area_m2 * length_m
        mass_kg = volume_m3 * density

        st.divider()
        st.subheader(t["results"])
        c1, c2, c3 = st.columns(3)
        c1.metric(t["inner"], f"{inner:.2f} mm")
        c2.metric(t["area"], f"{area_m2 * 1_000_000:.2f} mm²")
        c3.metric(t["volume"], f"{volume_m3 * 1_000_000:.2f} cm³")
        c4, c5 = st.columns(2)
        c4.metric(t["mass"], f"{mass_kg:.3f} kg")
        c5.metric(t["density"], f"{density:.0f} kg/m³")

        report = "\n".join([
            t["report_title"],
            f'{t["generated"]}: {datetime.now().astimezone().isoformat(timespec="minutes")}',
            f'{t["material"]}: {selected_label}',
            f'{t["diameter"]}: {diameter:.2f}',
            f'{t["thickness"]}: {thickness:.2f}',
            f'{t["length"]}: {length:.2f}',
            f'{t["inner"]}: {inner:.2f} mm',
            f'{t["area"]}: {area_m2 * 1_000_000:.2f} mm²',
            f'{t["volume"]}: {volume_m3 * 1_000_000:.2f} cm³',
            f'{t["mass"]}: {mass_kg:.3f} kg',
            f'{t["density"]}: {density:.0f} kg/m³',
            "",
            t["notice"],
        ])
        st.download_button(
            t["report"],
            data=report.encode("utf-8"),
            file_name="engenheiro-ai-relatorio.txt",
            mime="text/plain",
        )

hero()

if page == t["home"]:
    st.subheader(t["welcome"])
    st.write(t["intro"])
    a, b = st.columns(2)
    with a:
        st.markdown("### 🧮 " + t["calculator"])
        st.write(t["description"])
    with b:
        st.markdown("### 🌍 " + t["about"])
        st.write(t["about_body"])
    if st.button(t["calculator"], type="primary"):
        st.session_state["go_calculator"] = True
        st.rerun()
elif page == t["calculator"]:
    calculator()
else:
    st.subheader(t["about_title"])
    st.write(t["about_body"])
    st.markdown(f'**{t["founder"]}:** Augusto António')

st.divider()
st.caption(t["footer"] + " · © " + str(datetime.now().year))
