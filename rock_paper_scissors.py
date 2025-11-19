import streamlit as st
import random

st.title('Rock Paper Scissors Game')

moves = ['Rock', 'Paper', 'Scissors']
user_move = st.selectbox('Choose your move:', moves)

if st.button('Play'):
    computer_move = random.choice(moves)
    st.write(f"Computer chose: {computer_move}")
    
    if user_move == computer_move:
        result = "It's a tie!"
    elif (
        (user_move == 'Rock' and computer_move == 'Scissors') or
        (user_move == 'Paper' and computer_move == 'Rock') or
        (user_move == 'Scissors' and computer_move == 'Paper')
    ):
        result = "You win!"
    else:
        result = "You lose!"
    st.success(result)
