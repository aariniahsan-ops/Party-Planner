import streamlit as st
from openai import OpenAI
#@from grok import Grok
st.markdown(
    """
    <style>
    .stApp {
        background-color: #FFB6C1;
        }
    div[data-testid="stSpinner"] > div > :first-child {
    width: 60px !important;
    height: 60px !important;
}   
    div[data-testid="stSpinner"] p {
        font-size: 28px !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)
client= OpenAI( api_key=st.secrets["GROQ_API_KEY"], base_url="https://api.groq.com/openai/v1" )
tabs=st.tabs(["Cake Ideas🎂","Decoration Ideas🎈","Activity Ideas🎮"])
decoration_name=["Cake Ideas🎂","Decoration Ideas🎈","Activity Ideas🎮"]
st.title("Party Planner Studio")
st.image("https://images.unsplash.com/photo-1530103862676-de8c9debad1d?w=1000")
st.write("Plan the Perfect Party")
theme=st.text_input("1. What Theme is Your Party?:")
st.write("Your Selected Theme is:", theme)
budget=st.slider("2. Set Your Budget", min_value=100, max_value=5000)
guests=st.number_input("3.Choose Your Number of Guests")
venue=st.radio("4. Where is the Party?",["Indoors","Outdoors","Play Park"])
st.write("Selected Location:",venue)
if st.button("✨Generate Party Ideas✨"):
    st.write("Your Selected Theme is:", theme)
    st.subheader("Your AI Birthday Plan")
    with st.spinner("Planning your Party, Please wait a Moment..."):
        for i in range(3):
            prompt = (
                f"Give ONLY {decoration_name[i]} ideas for a {theme} theme party. "
                f"Do not include anything other than {decoration_name[i]} ideas. "
                f"The budget is {budget} rupees and there are {guests} guests. "
                f"The party is {venue}. "
                f"Answer ONLY as a markdown table with 3 columns: Item, Approx Cost (₹), Notes. "
                f"Give 4 to 5 rows. No text before or after the table."
            )
            response = client.chat.completions.create(
                model="openai/gpt-oss-20b",
                messages=[{"role": "user", "content": prompt}]
            )
            answer = response.choices[0].message.content
            with tabs[i]:
                st.write(answer)

    
