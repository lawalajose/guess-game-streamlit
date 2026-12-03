import streamlit as st
import pandas as pd
import random



st.title("Welcome to the Guess the Number game!")
st.title("I'm thinking of a number between 1 and 100. Can you guess what it is?")

if "random_number" not in st.session_state:
    st.session_state.random_number = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.won = False

guess_number = st.number_input(
    "Enter your guess:",
    min_value=1,
    max_value=100,
    step=1,
)

if st.button("Submit Guess") and not st.session_state.won:
    st.session_state.attempts += 1
    target = st.session_state.random_number

    if guess_number > target:
        st.warning("Your guess is too high. Guess again.")
    elif guess_number < target:
        st.info("Your guess is too low. Guess again.")
    else:
        st.session_state.won = True
        st.success(
            f"Congratulations! You guessed the correct number in "
            f"{st.session_state.attempts} tries!"
        )

if st.session_state.won and st.button("Play Again"):
    st.session_state.random_number = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.won = False
    st.rerun()
