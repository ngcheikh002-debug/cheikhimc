import streamlit as st

st.title("L’indice de masse corporelle (IMC)")
st.header("entrez vos informations")

poids = st.number_input("kou bakh diokhel sa poids(kg)", min_value=0.0, step=0.1)
taille = st.number_input("kou bakh sa taille(m)",min_value=0.0, step=0.01)

st.button("calcule")
if taille >0:
    imc = poids / (taille ** 2)
    st.write(imc)
    if imc <18.5:
        st.write("t'es maigre mon ami")
    elif 18.5<imc<25:
        st.write("mon ami tu te situe dans le normale")
    elif imc == 25.0:
        st.write("mon ami tu te situe dans le normale")
    elif 25<imc<30:
        st.write("mon ami t'es en surpoids")
    elif imc>30:
        st.write("kou bakh dagua obese dell dawi t'es obese bro")