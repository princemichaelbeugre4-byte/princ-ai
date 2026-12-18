import streamlit as st
import requests

API_KEY = st.secrets["OPENROUTER_API_KEY"]

st.set_page_config(page_title="PRINC-AI", page_icon="⚽")
st.title("⚽ PRINC-AI - Prédiction Foot")
st.write("Choisis 2 équipes, l'IA analyse et donne son pronostic !")

 
equipes = [# PREMIER LEAGUE - Angleterre
"Arsenal", "Man City", "Liverpool", "Chelsea", "Man United", "Tottenham", "Newcastle", "Aston Villa", "Brighton", "West Ham", "Brentford", "Fulham", "Crystal Palace", "Everton", "Nottingham Forest", "Wolves", "Bournemouth", "Leeds United", "Sunderland", "Burnley", "Hull City",LA LIGA - Espagne
"Real Madrid", "Barcelone", "Atletico Madrid", "Sevilla", "Real Sociedad", "Villarreal", "Real Betis", "Athletic Bilbao", "Valence", "Getafe", "Celta Vigo", "Osasuna", "Girona", "Rayo Vallecano", "Mallorca", "Alaves", "Las Palmas", "Leganes", "Espanyol", "Valladolid",
 # BUNDESLIGA - Allemagne
"Bayern Munich", "Dortmund", "RB Leipzig", "Bayer Leverkusen", "Stuttgart", "Frankfurt", "Wolfsburg", "Monchengladbach", "Freiburg", "Hoffenheim", "Werder Breme", "Augsburg", "Union Berlin", "Mainz", "Bochum", "Heidenheim", "St Pauli", "Holstein Kiel",
# SERIE A - Italie
"Inter Milan", "AC Milan", "Juventus", "Napoli", "AS Rome", "Lazio", "Atalanta", "Fiorentina", "Bologne", "Torino", "Udinese", "Genoa", "Cagliari", "Verone", "Parme", "Empoli", "Como", "Lecce", "Venise", "Monza",# LIGUE 1 + COUPE DE FRANCE - France
"PSG", "Marseille", "Lyon", "Monaco", "Lille", "Rennes", "Nice", "Lens", "Toulouse", "Montpellier", "Nantes", "Reims", "Strasbourg", "Le Havre", "Angers", "Auxerre", "Brest", "Saint-Etienne", "Metz", "Lorient", "Paris FC", "Dunkerque", "Guingamp", "Annecy", "Red Star", "Troyes", "Caen", "Sochaux", "Bordeaux", "Le Mans"
# EQUIPES NATIONALES - AFRIQUE
"Côte d'Ivoire", "Sénégal", "Nigeria", "Ghana", "Cameroun", "Maroc", "Algérie", "Egypte", "Mali", "Burkina Faso", "Guinée", "RD Congo", "Congo", "Togo", "Bénin", "Angola", "Zambie", "Afrique du Sud", "Tunisie", "Kenya", "Ethiopie", "Gabon", "Cap-Vert", "Guinée Equatoriale", "Mozambique", "Namibie", "Tanzanie", "Zimbabwe",
EQUIPES = [# EQUIPES NATIONALES - MONDE
"France", "Espagne", "Angleterre", "Allemagne", "Italie", "Portugal", "Belgique", "Pays-Bas", "Brésil", "Argentine", "Uruguay", "Colombie", "Mexique", "USA", "Japon", "Corée du Sud", "Croatie", "Suisse", "Danemark", "Suède", "Norvège", "Turquie", "Arabie Saoudite", "Qatar", "Australie", "Canada"
]

eq1 = st.selectbox("Equipe 1 (Domicile)", equipes, index=0)
eq2 = st.selectbox("Equipe 2 (Extérieur)", equipes, index=1)
prompt = f"""
Analyser le match {eq1} vs {eq2}
Tu dois aussi donner :
- Over / Under : +2.5 buts ou -2.5 buts ? Donne le % pour +2.5 et -2.5
- Over / Under : +1.5 buts ou -1.5 buts ? Donne le % pour +1.5 et -1.5
- Les deux équipes vont marquer ? OUI ou NON + le %
- Score exact le plus probable
"""
if st.button("🔮 ANALYSER AVEC PRINC-AI", use_container_width=True):
    if eq1 == eq2:
        st.warning("Choisis 2 équipes différentes !")
    else:
        with st.spinner("PRINC-AI analyse le match..."):
            prompt = f"Tu es un expert foot. Donne une analyse courte et claire pour {eq1} vs {eq2}. Donne : 1) Forme récente, 2) Pourcentage Victoire {eq1} / Nul / Victoire {eq2} (total 100%), 3) Score exact le plus probable, 4) Ton pronostic final en 1 phrase. Sois précis."
            try:
                r = requests.post(
                    "https://openrouter.ai/api/v1/chat/completions",
                    headers={"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"},
                    json={"model": "meta-llama/llama-3.1-8b-instruct", "messages": [{"role": "user", "content": prompt}]},
                    timeout=60
                )
                texte = r.json()["choices"][0]["message"]["content"]
                st.success(f"### {eq1} VS {eq2}")
                st.markdown(texte)
            except Exception as e:
                st.error(f"Erreur : {e}")
