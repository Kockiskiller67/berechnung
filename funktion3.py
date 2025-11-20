import streamlit as st

def umrechnen(zahl1):
    umr=zahl1*3.6
    return umr

st.image("speedometer-653246_1280.jpg","Math for all",width=400)


eingabe=st.number_input("Bitte gib eine Nummer ein!")
ButtonCalculate=st.button("Calculate!")
if ButtonCalculate:
    st.write("Das Umgerechnete ist:",umrechnen(eingabe))
    
