import streamlit as st
import langchain_helper as lch

st.set_page_config(page_title="Pet Name Generator", layout="centered")

st.sidebar.title("Settings")
animal_type = st.sidebar.selectbox(
    "What is your pet?", 
    ("Dog", "Cat", "Hamster", "Dragon", "Parrot", "Axolotl")
)

st.title("🐾 Cool Pet Name Generator")
st.markdown(f"Need a name for your new **{animal_type.lower()}**? Let AI handle the brainstorming.")

if st.button("Generate Names"):
    with st.spinner("Consulting the oracle..."):
        response = lch.pet_name_generator(animal_type)
        
        st.success("Done!")
        st.write(response)