import streamlit as st
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import random

st.title('🌊 AquaTherm Sudbury')

st.info('Integrated One-Health Decision Support for Greater Sudbury Watersheds & Vulnerable Residents')

st.header('🎯 Our Mission ')
with st.container(border = True):
  st.write('**The Core Purpose:** Bridging environmental watershed monitoring with clinical pharmacology to protect Greater Sudbury residents from overlapping summer heatwaves and toxic cyanobacteria blooms.')
  st.write('Equipping **Public Health Sudbury & Districts** planners and **community care teams** (pharmacists, nurses, and caregivers) with real-time algae risk forecasts, safe filtration guidance, and medication-aware hydration protocols.')
  st.image("https://www.vmcdn.ca/f/files/sudbury/images/LocalImages/210920_lg_public-health-opioids-photosized.jpg;w=960", width = "stretch")

st.header('🦠 What are Cyanobacterial Blooms?')
with st.container(border = True):
    st.write('Cyanobacterial blooms are a **rapid overgrowth** of photosynthetic bacteria in water that **can produce harmful toxins** (cyanotoxins), which are dangerous to the kidneys, liver, and other organ systems.')
    st.write('They frequently arise from excess nutrients, especially phosphorus (exceeding 20µg/L) in **fertilizer runoff, lawn care, and wastewater**. They work in combination with warm, calm, sunlit water, and are most common in late summer or early fall, though blooms can shift with wind and waves')
    st.write('⚠️ WARNING: Boiling water affected by cyanobacterial (blue-green algae) blooms **DOES NOT** make it safe to drink or cook with, and can actually make things worse. Heat kills bacteria and germs, but breaking open cyanobacteria cells can spill stored toxins into the water that are resistant to heat.')
    st.image("https://www.lgsonic.com/wp-content/uploads/cyanobacterial-blooms.jpg", caption = "Cyanobacterial bloom. Source: LG Sonic (https://www.lgsonic.com/cyanobacterial-blooms/)", width = "stretch")

st.header('👵🏻 Why are Seniors More Vulnerable?')
with st.container(border = True):
  st.write("**Blunted Thermoregulation:** Aging reduces sweat-gland output and skin blood flow, while common medications (anticholinergics and beta-blockers) further block the body's ability to cool down.")
  st.write("**Hydration & Electrolyte Trap:** Diuretics and SSRIs raise the risk of dangerous dilutional hyponatremia (low blood sodium) if a senior drinks large amounts of plain water during a heatwave without electrolytes.")
  st.write("**Compounded Water-Advisory Risk:** If a cyanobacteria bloom coincides with a heatwave, seniors relying on lake-fed private intakes or well/shoreline systems cannot safely boil contaminated water—and rapid dehydration accelerates microcystin liver and kidney toxicity.")

st.header('📉 Raw Phosphorus Data and Charts')  
with st.expander('Sudbury Lakes Data'):
  st.write('**Raw Phosphorus Levels**')
  df = pd.read_csv('https://raw.githubusercontent.com/strwbmvshroom/AquaTherm/refs/heads/master/LPP_Total_Phosphorus_2025.csv', encoding = 'latin1')
  lakes_township = ['SUDBURY', 'BRODER', 'MCKIM', 'WATERS', 'MACLENNAN', 'EDEN']
  sudbury_df = df[df['Township'].str.upper().str.contains('|'.join(lakes_township), na=False)]
  main_lakes = ['RAMSEY', 'KELLY', 'NEPAHWIN', 'LONG']
  mainLakes_df = sudbury_df[sudbury_df['Lake Name'].str.upper().str.contains('|'.join(main_lakes), na=False)]
  st.write(f"Showing {len(mainLakes_df)} Greater Sudbury lake records:")
  st.dataframe(mainLakes_df.astype(str))

with st.expander('Sudbury Lakes Phosphorus Levels'):
  st.line_chart(data = mainLakes_df, x = 'Date', y = 'Total Phosphorus 1 (ug/L)', color = 'Lake Name', width = 'stretch', use_container_width = True) 
  
with st.sidebar:
  with st.container(border = True):
    st.header('🌡️ Group 1: Watershed and Heat Conditions')
    selected_lake = st.selectbox('Nearest Sudbury Lake', ('RAMSEY', 'KELLY', 'NEPAHWIN', 'LONG'))
    lake_phosphorus = sudbury_df[sudbury_df['Lake Name'].str.upper().str.contains(selected_lake, na=False)]
    numeric_col = pd.to_numeric(lake_phosphorus['Total Phosphorus 1 (ug/L)'], errors = 'coerce')
    avg_phos = numeric_col.mean()
    st.write('Lake Phosphorus Levels')
   
    if pd.isna(avg_phos):
        st.write('No reading recorded')
    else:
        st.write(round(avg_phos, 1), 'µg/L')
      
    surface_water_temp = st.slider('Surface Water Temperature (°C)', 14.0, 30.0)
    rainfall = st.slider('7-Day Rainfall Runoff (mm)', 0.0, 65.0)
    
    with st.container(border = True):
      st.header('🏥 Group 2: Resident/Clinical Patient Profile')
      age = st.slider('Age', 1, 105)
      canopy_coverage = st.slider('Neighborhood Tree Canopy Coverage (%)', 5, 60)
      humidity = st.slider('Air Humidex/Heatwave Humidex (°C)', 18.0, 42.0)
      medications = st.multiselect('Active Medications (Select all that apply)', ('Diuretics', 'Beta-Blockers', 'SSRIs', 'Anticholinergics'))

st.header(selected_lake + ' Phosphorus levels')
st.info('Change the selected lake on the side bar to view the Phosphorus Level trends overtime.')
lake_phosphorus['Total Phosphorus 1 (ug/L)'] = numeric_col    
lake_phosphorus['Date'] = pd.to_datetime(lake_phosphorus['Date'])    
st.line_chart(data = lake_phosphorus, x = 'Date', y = 'Total Phosphorus 1 (ug/L)', color = 'Lake Name', use_container_width = True)   

clf = RandomForestClassifier(random_state = 42)
X_train = []
Y_train = []
random.seed(42)

for i in range(200):
  sim_avg_phos = random.uniform(0, 100)
  sim_surface_water_temp = random.uniform(14.0, 30.0)
  sim_rainfall = random.uniform(0.0, 65.0)

  X_train.append([sim_avg_phos, sim_surface_water_temp, sim_rainfall])
    
  if sim_avg_phos >= 20 and sim_surface_water_temp >= 21 and sim_rainfall >= 25:
    Y_train.append(1)
  elif sim_avg_phos >=20 and sim_surface_water_temp >= 21:
    Y_train.append(1)
  elif sim_avg_phos >=15 and sim_rainfall >= 25 and sim_surface_water_temp >= 21:
    Y_train.append(1)
  else:
    Y_train.append(0)

clf.fit(X_train, Y_train)
prediction = clf.predict_proba([[avg_phos, surface_water_temp, rainfall]])
bloom_prediction = round(prediction[0][1] * 100, 1)

st.header('🤖 Predictions and Forecasts')
st.info('Based on user inputs, here are the calculated risks for cyanobacterial bloom formation, senior patient vulnerability, and degree of risk.')
col1, col2, col3 = st.columns(3)
with col1:
  with st.container(border = True, height = 160):
    st.write('AquaTherm Bloom Forecast Percentage')
    st.header(f"{bloom_prediction}%")

clinical_risk = 0
if age >= 75 and  age <= 5 and age <= 105:
  clinical_risk = clinical_risk + 20
elif age >= 65 and age <=74:
  clinical_risk = clinical_risk + 14
elif age >= 50 and age <= 64:
  clinical_risk = clinical_risk + 6
else:
  clinical_risk = clinical_risk + 0

if canopy_coverage < 15:
  clinical_risk = clinical_risk + 15
elif canopy_coverage >= 15 and canopy_coverage < 29:
  clinical_risk = clinical_risk + 8
elif canopy_coverage >= 30 and canopy_coverage <= 60:
  clinical_risk = clinical_risk + 0

if humidity >= 40:
  clinical_risk = clinical_risk + 35
elif humidity >= 35 and humidity <=39:
  clinical_risk = clinical_risk + 25
elif humidity >= 30 and humidity <=34:
  clinical_risk = clinical_risk + 12
else:
  clinical_risk = clinical_risk + 0

for meds in medications:
  clinical_risk = clinical_risk + 10

if clinical_risk > 100:
  clinical_risk = 100

with col2:
  with st.container(border = True, height = 160):
    st.write('Clinical Patient Risk Percentage')
    st.header(f"{clinical_risk} %")

with col3:
  with st.container(border = True, height = 160):
    st.write('Degree of Risk')
    
    if bloom_prediction >= 60.0 and bloom_prediction <= 100.0 and clinical_risk >= 60 and clinical_risk <= 100:
      st.write(' ')
      st.header(":red[CRITICAL RISK]")
    elif bloom_prediction >= 60.0 and bloom_prediction <= 100.0 or clinical_risk >= 60 and clinical_risk <= 100:
      st.write(' ')
      st.header(":yellow[HIGH RISK]")
    elif bloom_prediction >= 30.0 or clinical_risk >= 30:
      st.write(' ')
      st.header(":yellow[MODERATE RISK]")
    else:
      st.write(' ')
      st.header(":green[LOW RISK]")

st.write('')
st.write('')
st.write('')
st.write('This application is still in the development phase and will further be engineered for improved machine learning accuracy, custom features, and other crucial calculations including economic costs.')
  
