import streamlit as st
import requests

API_KEY="353b92f6d4f4790102bdad378f39419f"

HEADERS = {"x-apisports-key": API_KEY}

def analyser_equipe(team_id):
    url = f"https://v3.football.api-sports.io/fixtures?team={team_id}&last=5"
    r = requests.get(url, headers=HEADERS).json()
    matchs = r.get("response", [])
    victoires = 0
    nuls = 0
    defaites = 0
    buts_marques = 0
    buts_encaisses = 0
    for m in matchs:
        equipe_dom = m["teams"]["home"]["id"]
        buts_dom = m["goals"]["home"]
        buts_ext = m["goals"]["away"]
        if buts_dom is None or buts_ext is None:
            continue
        if equipe_dom == team_id:
            buts_marques += buts_dom
            buts_encaisses += buts_ext
            if buts_dom > buts_ext: victoires += 1
            elif buts_dom == buts_ext: nuls += 1
            else: defaites += 1
        else:
            buts_marques += buts_ext
            buts_encaisses += buts_dom
            if buts_ext > buts_dom: victoires += 1
            elif buts_ext == buts_dom: nuls += 1
            else: defaites += 1
    return {"matchs": len(matchs), "victoires": victoires, "nuls": nuls, "defaites": defaites, "buts_marques": buts_marques, "buts_encaisses": buts_encaisses}

st.set_page_config(page_title="PRINC-AI", page_icon="⚽")
st.title("⚽ PRINC-AI")
st.write("Analyse IA - Pronostic Football")

equipes = {
    "Barcelone": 529,
    "Real Madrid": 54,
    "PSG": 85,
    "Liverpool": 40,
    "Man City": 50,
    "Arsenal": 42,
    "Chelsea": 49,
    "Inter": 505,
    "AC Milan": 489,
    "Bayern": 157,
}

eq1_nom = st.selectbox("Equipe 1 (Domicile)", list(equipes.keys()))
eq2_nom = st.selectbox("Equipe 2 (Exterieur)", list(equipes.keys()))

if st.button("ANALYSER AVEC PRINC-AI"):
    with st.spinner("PRINC-AI analyse..."):
        eq1 = analyser_equipe(equipes[eq1_nom])
        eq2 = analyser_equipe(equipes[eq2_nom])
        score1 = eq1["victoires"] * 3 + eq1["nuls"] + eq1["buts_marques"]
        score2 = eq2["victoires"] * 3 + eq2["nuls"] + eq2["buts_marques"]
        total = score1 + score2
        if total == 0: total = 1
        pct1 = int(score1 / total * 100)
        pct2 = int(score2 / total * 100)
        pct_nul = 100 - pct1 - pct2
        st.success("--- RESULTAT PRINC-AI ---")
        st.write(f"{eq1_nom} : {eq1['victoires']}V - {eq1['nuls']}N - {eq1['defaites']}D | Buts: {eq1['buts_marques']}")
        st.write(f"{eq2_nom} : {eq2['victoires']}V - {eq2['nuls']}N - {eq2['defaites']}D | Buts: {eq2['buts_marques']}")
        st.write(f"Victoire {eq1_nom} : {pct1}%")
        st.write(f"Match Nul : {pct_nul}%")
        st.write(f"Victoire {eq2_nom} : {pct2}%")
