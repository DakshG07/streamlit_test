import random

import streamlit as st

st.selectbox("Your Grade", ['A', 'B', 'C', 'D', 'F'])

if "label" not in st.session_state:
    st.session_state.label = 67

def random_number():
    st.session_state.label = random.randint(1, 100)

st.button("Random Number", on_click=random_number)
st.write(st.session_state.label)