# 🌊 AquaTherm Sudbury 

🤖 **An Explainable Machine Learning & Pharmacological Triage Platform for Climate-Driven Cyanobacteria Blooms and Heat-Hydration Safety**

*AquaTherm Sudbury* is a "One Health" environmental and clinical decision-support system built in Python and Streamlit. It addresses two interconnected public health risks triggered by extreme summer heatwaves in Greater Sudbury: **toxic blue-green algae (cyanobacteria) blooms** in municipal watersheds and **medication-induced heat stroke** in vulnerable residents.

## Demo App

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://aquatherm-sudbury.streamlit.app/))

## GitHub Codespaces

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/streamlit/app-starter-kit?quickstart=1)

## Key Features & System Architecture

* **🦠 Watershed & Cyanobacteria ML Forecaster (``):** Evaluates surface water temperature, air humidex, total phosphorus, 7-day rainfall runoff, and dissolved oxygen across Greater Sudbury lakes (*Ramsey Lake, Lake Wanapitei, Nepahwin Lake, and Kelly Lake*). Benchmarks
**Logistic Regression** against a **Random Forest Classifier** with feature-importance explainability and issues **Granular Activated Carbon (GAC)** filtration alerts (warning against boiling water, which lyses cyanobacteria cells and concentrates heat-stable microcystin toxins).

* **🏥 Clinical Heat & Safe Hydration Triage (``):** Screens vulnerable patients based on age, neighborhood tree-canopy coverage, and active medications (*diuretics, beta-blockers, SSRIs, anticholinergics*). Incorporates clinical hydration guardrails to prevent dilutional hyponatremia and fluid overload while cross-checking local watershed cyanotoxin alerts.

* **🏢 Municipal Engineering & Policy Simulator (``):** An interactive cost-benefit sandbox allowing planners to model how expanding urban tree canopy, cutting watershed phosphorus runoff, and deploying portable filtration/cooling kits reduce emergency department visits and healthcare costs.

## Resources Used for App Integration

This is filler text, please replace this with a explanatory text about further relevant resources for this repo
- Resource 1: Ontario Lakes Phosphorus Levels - [(https://data.ontario.ca/en/dataset/ontario-lake-partner/resource/1a36234b-3b97-451c-8965-0050e7f283cf)]
- Resource 2: SciKit Learner Random Forest Classifier - [(https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestClassifier.html)]
