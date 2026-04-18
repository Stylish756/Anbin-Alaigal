import streamlit as st

# Web page-oda title and icon (Browser tab-la theriyum)
st.set_page_config(page_title="Anbin Alaigal", page_icon="🌊")

# Main Heading
st.title("Welcome to Anbin Alaigal 🌊❤️")

# Subheading and text
st.subheader("Anbu alaigalai pola appu vin kaathal oyaamal vanthu konde irukkum...")
st.write("Ithu thaan yennoda new web page!")

# Button and action
if st.button("Alaigalai unara click pannunga"):
    st.balloons()
    st.success("Anbu alaigal ungalai thedi vanthu vittathu! ✨")
