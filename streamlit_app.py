import streamlit as st
import pandas as pd

st.title('🌊 AquaTherm Sudbury')
st.info('Integrated One-Health Decision Support for Greater Sudbury Watersheds & Vulnerable Residents')

with st.expander('Sudbury Lakes Data'):
  st.write('**Raw Phosphorus Levels**')
  df = pd.read_csv('https://raw.githubusercontent.com/strwbmvshroom/AquaTherm/refs/heads/master/LPP_Total_Phosphorus_2025.csv', encoding = 'latin1')
  lakes_township = ['SUDBURY', 'BRODER', 'MCKIM', 'WATERS', 'MACLENNAN', 'EDEN']
  sudbury_df = df[df['Township'].str.upper().str.contains('|'.join(lakes_township), na=False)]
  st.write(f"Showing {len(sudbury_df)} Greater Sudbury lake records:")
  st.dataframe(sudbury_df.astype(str))

with st.expander('Sudbury Lakes Phosphorus Levels'):
  st.line_chart(data = df, x = 'Total Phosphorus 2 (ug/L)', y = 'Lake Name'), color = 'Lake Name', width = 'stretch', height = "content", use_container_width = True, alt = None) 
               
  
                

  
  
