import streamlit as st
from openai import OpenAI

#Connect with OpenAI
client=OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

#App title
st.title("NAME ROASTER")
st.write("Enter your name and let AI roast it")
name=st.text_input("What is your name?")

#Roast button
if st.button("Roast me"):
	if name:
		response=client.responses.create(
			model="gpt-5.6-luna",
			input=f""" Roast name {name}.
			Make it funny,playful, and harmless.
			Don't make jokes about protected characterstics, serious illnesses, or
			anuthing genuinely cruel.""")
		st.subheader(f"Roast for {name}")
		st.write(response.output_text)
	else:
		st.warning("Please enter a name first!")
			
