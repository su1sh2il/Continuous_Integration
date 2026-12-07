import streamlit as st 

# stremlit UI
st.title("power calculator")
st.write("Enter a number to calculate its square, cube, and fifth power")

# Get user input
n = st.number_input("enter an integer", value = 1, step =1)

# calculate result
square = n**2
cube = n**3
fourth_power = n**4
fifth_power = n**5

# Display result
st.write(f"The square of {n} is: {square}")
st.write(f"The cube of {n} is: {cube}")
st.write(f"The fourth power of {n} is: {fourth_power}")
st.write(f"The fifth power of {n} is: {fifth_power}")


