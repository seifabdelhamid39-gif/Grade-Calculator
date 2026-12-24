import streamlit as st

st.title("Grade Calculator")

student_score = st.number_input("Student score", value=42.0)
total_score = st.number_input("Total score", value=50.0)

if st.button("Calculate"):
  if total_score > 0:
    percentage = (student_score / total_score) * 100
    

    if percentage >= 50:
      st.success("Congratulations! You passed.")
    else:
      st.error("You did not pass.")
  else:
      st.error("Total score must be greater than zero.")