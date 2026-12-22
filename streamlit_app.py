import streamlit as st
import pandas as pd

st.title('🌊 AquaTherm Sudbury: ML Watershed Forecasting & Clinical Hydration Triage')
st.info('Integrated One-Health Decision Support for Greater Sudbury Watersheds & Vulnerable Residents')

with st.expander('Sudbury Lakes Data'):
  st.write('**Raw Phosphorus Levels**')
  df = pd.read_csv('https://raw.githubusercontent.com/strwbmvshroom/AquaTherm/refs/heads/master/LPP_Total_Phosphorus_2025.csv', encoding = 'latin1')
  sudbury_lakes = ['RAMSEY', 'KELLY', 'LONG', 'NEPAHWIN', 'WANAPATAE']
  st.dataframe = sudbury_lakes
  
