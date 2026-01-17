import streamlit as st
import requests
import random

st.title("🌟 Random Quote Generator")
st.write("Get inspired daily with quotes on *study*, *discipline*, and *health*!")

# Local list you can expand
local_quotes = [
    "Success is the sum of small efforts, repeated day in and day out.",
    "Discipline is the bridge between goals and accomplishment.",
    "Health is the greatest gift, contentment the greatest wealth.",
    "Study while others are sleeping; work while others are loafing.",
    "Strength does not come from physical capacity. It comes from an indomitable will."
]

# Function to fetch a quote from the Quote Garden API
def fetch_online_quote():
    try:
        response = requests.get("https://quote-garden.herokuapp.com/api/v3/quotes/random")
        data = response.json()
        quote_obj = data['data'][0]  # Get the first quote
        return f"{quote_obj['quote']} — {quote_obj['quoteAuthor']}"
    except Exception as e:
        return None

# Dropdown to choose source
source = st.selectbox("Choose quote source:", ["Random Online Quote", "Local Collection"])

if st.button("Generate Quote"):
    if source == "Random Online Quote":
        quote = fetch_online_quote()
        if quote:
            st.write(f"> {quote}")
        else:
            st.error("Couldn’t fetch online quote. Here’s a local one instead.")
            st.write(f"> {random.choice(local_quotes)}")
    else:
        st.write(f"> {random.choice(local_quotes)}")
