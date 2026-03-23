import streamlit as st
import requests
import io

st.title("Mon Lecteur Personnel")

# Zone pour mettre ta clé magique
api_key = st.text_input("V8kvppYJoYqSL61Tr8Dn :", type="password")

# Zone pour mettre le texte
texte = st.text_area("Écris ou colle ton texte ici :")

if st.button("Faire lire par ma voix"):
    if not api_key or not texte:
        st.error("Il manque la clé ou le texte !")
    else:
        st.info("Chargement en cours...")
        
        # On demande à ElevenLabs de transformer le texte en son
        url = "https://api.elevenlabs.io/v1/text-to-speech/21m00Tcm4TlvDq8ikWAM" # Voix par défaut
        headers = {"xi-api-key": api_key, "Content-Type": "application/json"}
        data = {"text": texte, "model_id": "eleven_multilingual_v2"}
        
        response = requests.post(url, json=data, headers=headers)
        
        if response.status_code == 200:
            st.audio(response.content)
            st.download_button("Télécharger l'enregistrement", response.content, "ma_lecture.mp3")
        else:
            st.error("Erreur. Vérifie ta clé API.")
