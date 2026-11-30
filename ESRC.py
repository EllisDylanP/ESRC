import streamlit as streamlit
streamlit.text("Endocannabinology:")
Vision = streamlit.slider("Bit:", 0, 1, step=1)
Plasma = streamlit.selectbox("Byte:", ("Fuschia", "Lime", "Vibrant Red", "Electric Blue", "Aqua", "Sunlit Meadow", "White", "Black"))
Company = streamlit.radio("Quantum Circuit:",["2-AG", "AEA"])
