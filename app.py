import streamlit as st
import requests

API_KEY = st.secrets["OPENROUTER_API_KEY"]

st.set_page_config(page_title="PRINC-AI", page_icon="⚽")
st.title("⚽ PRINC-AI - Prédiction Foot")
st.write("Choisis 2 équipes, l'IA analyse et donne son pronostic !")

 
equipes = [# PREMIER LEAGUE - Angleterre
"Arsenal", "Man City", "Liverpool", "Chelsea", "Man United", "Tottenham", "Newcastle", "Aston Villa", "Brighton", "West Ham", "Brentford", "Fulham", "Crystal Palace", "Everton", "Nottingham Forest", "Wolves", "Bournemouth", "Leeds United", "Sunderland", "Burnley", "Hull City",#LA LIGA - Espagne
"Real Madrid", "Barcelone", "Atletico Madrid", "Sevilla", "Real Sociedad", "Villarreal", "Real Betis", "Athletic Bilbao", "Valence", "Getafe", "Celta Vigo", "Osasuna", "Girona", "Rayo Vallecano", "Mallorca", "Alaves", "Las Palmas", "Leganes", "Espanyol", "Valladolid",
 # BUNDESLIGA - Allemagne
"Bayern Munich", "Dortmund", "RB Leipzig", "Bayer Leverkusen", "Stuttgart", "Frankfurt", "Wolfsburg", "Monchengladbach", "Freiburg", "Hoffenheim", "Werder Breme", "Augsburg", "Union Berlin", "Mainz", "Bochum", "Heidenheim", "St Pauli", "Holstein Kiel",
# SERIE A - Italie
"Inter Milan", "AC Milan", "Juventus", "Napoli", "AS Rome", "Lazio", "Atalanta", "Fiorentina", "Bologne", "Torino", "Udinese", "Genoa", "Cagliari", "Verone", "Parme", "Empoli", "Como", "Lecce", "Venise", "Monza",# LIGUE 1 + COUPE DE FRANCE - France
"PSG", "Marseille", "Lyon", "Monaco", "Lille", "Rennes", "Nice", "Lens", "Toulouse", "Montpellier", "Nantes", "Reims", "Strasbourg", "Le Havre", "Angers", "Auxerre", "Brest", "Saint-Etienne", "Metz", "Lorient", "Paris FC", "Dunkerque", "Guingamp", "Annecy", "Red Star", "Troyes", "Caen", "Sochaux", "Bordeaux", "Le Mans"]

eq1 = st.selectbox("Equipe 1 (Domicile)", equipes, index=0)
eq2 = st.selectbox("Equipe 2 (Extérieur)", equipes, index=1)
st.subheader("Infos pour une analyse plus fiable")
forme1 = st.text_input("Forme Equipe 1 (ex: WWWWD)", value="WWWDW")
forme2 = st.text_input("Forme Equipe 2 (ex: WLLDW)", value="WLWDW")
absents1 = st.text_input("Absents Equipe 1", value="Aucun")
absents2 = st.text_input("Absents Equipe 2", value="Aucun")
if st.button("🔮 ANALYSER AVEC PRINC-AI", use_container_width=True):
    if eq1 == eq2:
        st.warning("Choisis 2 équipes différentes !")
    else:
        with st.spinner("PRINC-AI analyse le match..."):
            prompt = f"Tu es un expert foot. Donne une analyse courte et claire pour {eq1} vs {eq2}. Donne : 1) Forme récente, 2) Pourcentage Victoire {eq1} / Nul / Victoire {eq2} (total 100%), 3) Score exact le plus probable, 4) Ton pronostic final en 1 phrase. Sois précis."
            try:
                r = requests.post(
                    "Tu es un analyste pro. Match: {eq1} (Domicile) vs {eq2} (Exterieur). Forme {eq1}: {forme1}, Forme {eq2}: {forme2}. Absents {eq1}: {absents1}, Absents {eq2}: {absents2}. Donne: % Victoire / Nul / Victoire total 100%, Score exact, Over +2.5 % et -2.5 %, Over +1.5 % et -1.5 %, Les deux marquent OUI ou NON + %, et 2 phrases d'explication avec la forme et les absents. ",
                    headers={"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"},
                    json={"model": "meta-llama/llama-3.1-8b-instruct", "messages": [{"role": "user", "content": prompt}]},
                    timeout=60
                )
                texte = r.json()["choices"][0]["message"]["content"]
                st.success(f"### {eq1} VS {eq2}")
                st.markdown(texte)
            except Exception as e:
                st.error(f"Erreur : {e}")
