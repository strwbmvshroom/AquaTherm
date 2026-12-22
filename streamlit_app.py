import streamlit as st
import pandas as pd

st.title('🌊 AquaTherm Sudbury')
st.info('Integrated One-Health Decision Support for Greater Sudbury Watersheds & Vulnerable Residents')

with st.expander('Sudbury Lakes Data'):
  st.write('**Raw Phosphorus Levels**')
  df = pd.read_csv('https://raw.githubusercontent.com/strwbmvshroom/AquaTherm/refs/heads/master/LPP_Total_Phosphorus_2025.csv', encoding = 'latin1')
  sudbury_lakes = ['LONG', 'RAMSEY', 'WANAPITEI', 'NEPAHWIN', 'KELLY']
  sudbury_df = df[df['Lake Name'].str.upper().str.contains('|'.join(sudbury_lakes), na=False)]
  st.write(f"Showing {len(sudbury_df)} Greater Sudbury lake records:")
  st.dataframe(sudbury_df.astype(str))
               
  
                

  
  
