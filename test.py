import streamlit as st

st.set_page_config(page_title="My First App")

st.title("Welcome Gopalakrishnan!")

name = st.text_input("Enter your name")

age = st.number_input(
    "Enter your age",
    min_value=1,
    max_value=100,
    value=25
)
city = st.selectbox(
    "Select your city",
    ["Chennai", "Bangalore", "Hyderabad", "Mumbai", "Delhi"]
)

experience = st.slider(
    "Select your experience",
    min_value=0,
    max_value=20,
    value=5,
    step=1
)

if st.button("Submit"):
    st.success(f"Welcome {name}!")
    st.write(f"You are {age} years old.")
    st.write(f"You live in {city}.")
    st.write(f"You have {experience} years of experience.")

st.write("My first interactive Streamlit application.")
