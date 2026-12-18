import streamlit as st
import requests

API_KEY = "API_KEY = st.secrets["OPENROUTER_API_KEY"]"

st.set_page_config(page_title="PRINC-AI", page_icon="⚽")
st.title("⚽ PRINC-AI - Prédiction Foot")
st.write("Choisis 2 équipes, l'IA analyse et donne son pronostic !")

equipes = ["FC Barcelone","Real Madrid","PSG","Manchester City","Arsenal","Chelsea","Liverpool","Bayern Munich","Inter Milan","AC Milan","Juventus","Dortmund","Ajax","Porto","Côte d'Ivoire","Maroc","Sénégal","Nigeria"]

eq1 = st.selectbox("Equipe 1 (Domicile)", equipes, index=0)
eq2 = st.selectbox("Equipe 2 (Extérieur)", equipes, index=1)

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
