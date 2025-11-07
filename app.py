# import streamlit as st
# import pickle
# import pandas as pd
# import json
# import os
# import streamlit as st
# from database_auth import auth_guard
# import matplotlib.pyplot as plt
# import datetime


# # 🔐 AUTHENTICATION GUARD - MUST BE AT TOP
# auth_guard()

# # ✅ Only authenticated users can see below this line
# st.title("🌾 Crop Yield Predictor")
# st.write("Provide the details below to predict the crop yield per hectare.")

# # ... REST OF YOUR EXISTING app.py CODE CONTINUES HERE ...
# # Your existing model loading, prediction functions, and UI code

# # --- PAGE CONFIGURATION ---
# st.set_page_config(
#     page_title="Crop Yield Predictor",
#     layout="centered",
#     initial_sidebar_state="collapsed"
# )

# # --- CUSTOM STYLING ---
# def load_css():
#     """Inject custom CSS for a modern, dark theme."""
#     st.markdown("""
#     <style>
#         /* General App Styling */
#         .stApp {
#             background-color: #0E1117;
#             color: #FAFAFA;
#         }

#         /* Title */
#         h1 {
#             color: #FFFFFF;
#             font-weight: 600;
#         }

#         /* Subheader */
#         h2, h3, h4, h5, h6 {
#             color: #E0E0E0;
#         }

#         /* Input Widgets */
#         .stTextInput > div > div > input,
#         .stNumberInput > div > div > input,
#         .stSelectbox > div > div {
#             background-color: #262730;
#             border-radius: 0.5rem;
#             border: 1px solid #4A4A4A;
#             color: #FAFAFA;
#         }
        
#         /* Dropdown menu items */
#         .st-emotion-cache-10xt3n5 {
#              border-radius: 0.5rem;
#         }

#         /* Button Styling */
#         .stButton > button {
#             background-color: #007BFF;
#             color: #FFFFFF;
#             border: none;
#             border-radius: 0.5rem;
#             padding: 0.75rem 1.5rem;
#             font-weight: 600;
#             transition: background-color 0.3s ease;
#         }
#         .stButton > button:hover {
#             background-color: #0056b3;
#         }
#         .stButton > button:focus {
#             box-shadow: 0 0 0 2px #007BFF;
#             outline: none;
#         }
        
#         /* Prediction Box Styling */
#         .prediction-box {
#             background-color: #262730;
#             border: 1px solid #007BFF;
#             border-radius: 0.75rem;
#             padding: 2rem;
#             text-align: center;
#             margin-top: 2rem;
#         }
#         .prediction-box p {
#             font-size: 1.25rem;
#             margin-bottom: 0.5rem;
#             color: #E0E0E0;
#         }
#         .prediction-box .value {
#             font-size: 2.5rem;
#             font-weight: 700;
#             color: #00C49F; /* A vibrant green for the result */
#         }
#     </style>
#     """, unsafe_allow_html=True)

# load_css()


# # --- FILE LOADING ---
# @st.cache_resource
# def load_model(model_path='crop_yield_model.pkl'):
#     """Load the trained machine learning model and encoders."""
#     if not os.path.exists(model_path):
#         st.error(f"Model file not found at '{model_path}'. Please run the 'ml model.ipynb' notebook to generate it.")
#         return None, None, None
#     try:
#         with open(model_path, 'rb') as file:
#             data = pickle.load(file)
#         model = data['model']
#         le_area = data['le_area']
#         le_item = data['le_item']
#         return model, le_area, le_item
#     except Exception as e:
#         st.error(f"Error loading model file: {e}")
#         return None, None, None

# @st.cache_data
# def load_dropdown_data(data_path='dropdown_data.json'):
#     """Load country and crop data for dropdowns."""
#     if not os.path.exists(data_path):
#         st.error(f"Dropdown data file not found at '{data_path}'. Please run 'generate_dropdown_data.py' to create it.")
#         return None, None
#     try:
#         with open(data_path, 'r') as f:
#             data = json.load(f)
#         return data['areas'], data['items']
#     except Exception as e:
#         st.error(f"Error loading dropdown data file: {e}")
#         return None, None

# # Load all necessary files
# model, le_area, le_item = load_model()
# areas, items = load_dropdown_data()


# # --- PREDICTION FUNCTION ---
# def predict_yield(area, item, year, rainfall, pesticides, temp):
#     """
#     Preprocesses input and returns the predicted crop yield.
#     Returns None if any encoder transform fails.
#     """
#     if model is None or le_area is None or le_item is None:
#         st.warning("Model is not loaded. Cannot make a prediction.")
#         return None
        
#     try:
#         # Transform categorical features
#         area_encoded = le_area.transform([area])[0]
#         item_encoded = le_item.transform([item])[0]

#         # Create a DataFrame for prediction with the correct column names
#         # These names must exactly match the ones used during model training.
#         features = pd.DataFrame([[
#             year,
#             rainfall,
#             pesticides,
#             temp,
#             area_encoded,
#             item_encoded
#         ]], columns=['Year', 'rainfall', 'pesticides_tonnes', 'avg_temp', 'Area_encoded', 'Item_encoded'])

#         # Make prediction
#         prediction = model.predict(features)[0]
#         return prediction

#     except ValueError as e:
#         st.error(f"It seems one of the selected options ('{area}' or '{item}') was not seen during model training. Please check your data or retrain the model. Error: {e}")
#         return None
#     except Exception as e:
#         st.error(f"An unexpected error occurred during prediction: {e}")
#         return None


# # --- STREAMLIT UI ---
# st.title("🌾 Crop Yield Predictor")
# st.write("Provide the details below to predict the crop yield per hectare.")

# if model is not None and areas is not None:
#     # Create columns for a cleaner layout
#     col1, col2 = st.columns(2)

#     with col1:
#         year = st.number_input("Year", min_value=1990, max_value=2030, value=2024, step=1)
#         area = st.selectbox("Country", options=sorted(areas))
#         rainfall_input = st.number_input("Average Rainfall (mm/year)", min_value=0.0, value=1000.0, step=50.0)

#     with col2:
#         pesticides = st.number_input("Pesticides (tonnes)", min_value=0.0, value=100.0, step=10.0)
#         item = st.selectbox("Crop", options=sorted(items))
#         temp = st.number_input("Average Temperature (°C)", min_value=-20.0, max_value=50.0, value=20.0, step=1.0)

#     # Prediction button
#     if st.button("Predict Yield", use_container_width=True):
#         # Pass the rainfall input to the prediction function with the correct variable name
#         prediction = predict_yield(area, item, year, rainfall_input, pesticides, temp)

#         if prediction is not None:
#             # Display result in the custom styled box
#             st.markdown(
#                 f"""
#                 <div class="prediction-box">
#                     <p>Predicted Yield (hg/ha)</p>
#                     <p class="value">{prediction:,.2f}</p>
#                 </div>
#                 """,
#                 unsafe_allow_html=True
#             )


#Modified Code

# import streamlit as st
# import pickle
# import pandas as pd
# import json
# import os
# import matplotlib
# import matplotlib.pyplot as plt
# import datetime
# import numpy as np
# from database_auth import auth_guard

# # Set matplotlib backend for Streamlit compatibility
# matplotlib.use('Agg')

# # 🔐 AUTHENTICATION GUARD - MUST BE AT TOP
# auth_guard()

# # --- PAGE CONFIGURATION ---
# st.set_page_config(
#     page_title="Crop Yield Predictor",
#     layout="centered",
#     initial_sidebar_state="collapsed"
# )

# # --- CUSTOM STYLING ---
# def load_css():
#     """Inject custom CSS for a modern, dark theme."""
#     st.markdown("""
#     <style>
#         /* General App Styling */
#         .stApp {
#             background-color: #0E1117;
#             color: #FAFAFA;
#         }

#         /* Title */
#         h1 {
#             color: #FFFFFF;
#             font-weight: 600;
#         }

#         /* Subheader */
#         h2, h3, h4, h5, h6 {
#             color: #E0E0E0;
#         }

#         /* Input Widgets */
#         .stTextInput > div > div > input,
#         .stNumberInput > div > div > input,
#         .stSelectbox > div > div {
#             background-color: #262730;
#             border-radius: 0.5rem;
#             border: 1px solid #4A4A4A;
#             color: #FAFAFA;
#         }
        
#         /* Dropdown menu items */
#         .st-emotion-cache-10xt3n5 {
#              border-radius: 0.5rem;
#         }

#         /* Button Styling */
#         .stButton > button {
#             background-color: #007BFF;
#             color: #FFFFFF;
#             border: none;
#             border-radius: 0.5rem;
#             padding: 0.75rem 1.5rem;
#             font-weight: 600;
#             transition: background-color 0.3s ease;
#         }
#         .stButton > button:hover {
#             background-color: #0056b3;
#         }
#         .stButton > button:focus {
#             box-shadow: 0 0 0 2px #007BFF;
#             outline: none;
#         }
        
#         /* Prediction Box Styling */
#         .prediction-box {
#             background-color: #262730;
#             border: 1px solid #007BFF;
#             border-radius: 0.75rem;
#             padding: 2rem;
#             text-align: center;
#             margin-top: 2rem;
#         }
#         .prediction-box p {
#             font-size: 1.25rem;
#             margin-bottom: 0.5rem;
#             color: #E0E0E0;
#         }
#         .prediction-box .value {
#             font-size: 2.5rem;
#             font-weight: 700;
#             color: #00C49F; /* A vibrant green for the result */
#         }
        
#         /* Scenario Comparison Styling */
#         .scenario-box {
#             background-color: #1E1E1E;
#             border: 1px solid #444;
#             border-radius: 0.5rem;
#             padding: 1rem;
#             margin: 0.5rem 0;
#         }
#     </style>
#     """, unsafe_allow_html=True)

# load_css()

# # --- FILE LOADING ---
# @st.cache_resource
# def load_model(model_path='crop_yield_model.pkl'):
#     """Load the trained machine learning model and encoders."""
#     if not os.path.exists(model_path):
#         st.error(f"Model file not found at '{model_path}'. Please run the 'ml model.ipynb' notebook to generate it.")
#         return None, None, None
#     try:
#         with open(model_path, 'rb') as file:
#             data = pickle.load(file)
#         model = data['model']
#         le_area = data['le_area']
#         le_item = data['le_item']
#         return model, le_area, le_item
#     except Exception as e:
#         st.error(f"Error loading model file: {e}")
#         return None, None, None

# @st.cache_data
# def load_dropdown_data(data_path='dropdown_data.json'):
#     """Load country and crop data for dropdowns."""
#     if not os.path.exists(data_path):
#         st.error(f"Dropdown data file not found at '{data_path}'. Please run 'generate_dropdown_data.py' to create it.")
#         return None, None
#     try:
#         with open(data_path, 'r') as f:
#             data = json.load(f)
#         return data['areas'], data['items']
#     except Exception as e:
#         st.error(f"Error loading dropdown data file: {e}")
#         return None, None

# # --- NEW FEATURE FUNCTIONS ---

# def plot_feature_importance(model, features):
#     """Plot feature importance chart"""
#     importance = model.feature_importances_
#     feature_names = features
    
#     # Create DataFrame for sorting
#     feature_imp = pd.DataFrame({
#         'feature': feature_names,
#         'importance': importance
#     }).sort_values('importance', ascending=True)
    
#     # Create plot
#     fig, ax = plt.subplots(figsize=(10, 6))
#     bars = ax.barh(feature_imp['feature'], feature_imp['importance'], color='#007BFF')
#     ax.set_xlabel('Feature Importance', fontsize=12)
#     ax.set_title('What Factors Most Affect Crop Yield?', fontsize=14, fontweight='bold')
#     ax.grid(axis='x', alpha=0.3)
    
#     # Add value labels on bars
#     for bar in bars:
#         width = bar.get_width()
#         ax.text(width + 0.01, bar.get_y() + bar.get_height()/2, 
#                 f'{width:.3f}', ha='left', va='center', fontsize=10)
    
#     plt.tight_layout()
#     return fig

# def save_prediction_history(username, inputs, prediction):
#     """Save prediction to user's history"""
#     history_file = f"user_{username}_history.json"
    
#     # Load existing history
#     try:
#         with open(history_file, 'r') as f:
#             history = json.load(f)
#     except:
#         history = []
    
#     # Add new prediction
#     history.append({
#         'timestamp': datetime.datetime.now().isoformat(),
#         'inputs': inputs,
#         'prediction': float(prediction)  # Convert to float for JSON serialization
#     })
    
#     # Keep only last 20 predictions
#     history = history[-20:]
    
#     # Save back to file
#     with open(history_file, 'w') as f:
#         json.dump(history, f, indent=2)
    
#     return history

# def load_prediction_history(username):
#     """Load user's prediction history"""
#     history_file = f"user_{username}_history.json"
#     try:
#         with open(history_file, 'r') as f:
#             return json.load(f)
#     except:
#         return []

# def export_predictions_to_csv(history, filename="crop_predictions.csv"):
#     """Export prediction history to CSV"""
#     if not history:
#         return None
    
#     # Convert to DataFrame
#     export_data = []
#     for pred in history:
#         export_data.append({
#             'Timestamp': pred['timestamp'],
#             'Country': pred['inputs']['country'],
#             'Crop': pred['inputs']['crop'],
#             'Year': pred['inputs']['year'],
#             'Rainfall_mm': pred['inputs']['rainfall'],
#             'Pesticides_tonnes': pred['inputs']['pesticides'],
#             'Temperature_C': pred['inputs']['temperature'],
#             'Predicted_Yield_hg_ha': pred['prediction']
#         })
    
#     df = pd.DataFrame(export_data)
#     csv = df.to_csv(index=False)
#     return csv

# # --- PREDICTION FUNCTION ---
# def predict_yield(area, item, year, rainfall, pesticides, temp):
#     """
#     Preprocesses input and returns the predicted crop yield.
#     Returns None if any encoder transform fails.
#     """
#     if model is None or le_area is None or le_item is None:
#         st.warning("Model is not loaded. Cannot make a prediction.")
#         return None
        
#     try:
#         # Transform categorical features
#         area_encoded = le_area.transform([area])[0]
#         item_encoded = le_item.transform([item])[0]

#         # Create a DataFrame for prediction with the correct column names
#         features = pd.DataFrame([[
#             year,
#             rainfall,
#             pesticides,
#             temp,
#             area_encoded,
#             item_encoded
#         ]], columns=['Year', 'rainfall', 'pesticides_tonnes', 'avg_temp', 'Area_encoded', 'Item_encoded'])

#         # Make prediction
#         prediction = model.predict(features)[0]
#         return prediction

#     except ValueError as e:
#         st.error(f"It seems one of the selected options ('{area}' or '{item}') was not seen during model training. Please check your data or retrain the model. Error: {e}")
#         return None
#     except Exception as e:
#         st.error(f"An unexpected error occurred during prediction: {e}")
#         return None

# # --- MAIN APPLICATION ---

# # Load all necessary files
# model, le_area, le_item = load_model()
# areas, items = load_dropdown_data()

# # ✅ Only authenticated users can see below this line
# st.title("🌾 Crop Yield Predictor")
# st.write("Provide the details below to predict the crop yield per hectare.")

# if model is not None and areas is not None:
#     # Store current selections in session state for scenario comparison
#     if 'current_area' not in st.session_state:
#         st.session_state.current_area = sorted(areas)[0] if areas else "India"
#     if 'current_item' not in st.session_state:
#         st.session_state.current_item = sorted(items)[0] if items else "Wheat"
    
#     # Create columns for a cleaner layout
#     col1, col2 = st.columns(2)

#     with col1:
#         year = st.number_input("Year", min_value=1990, max_value=2030, value=2024, step=1)
#         area = st.selectbox("Country", options=sorted(areas), key="main_area")
#         rainfall_input = st.number_input("Average Rainfall (mm/year)", min_value=0.0, value=1000.0, step=50.0, key="main_rainfall")

#     with col2:
#         pesticides = st.number_input("Pesticides (tonnes)", min_value=0.0, value=100.0, step=10.0, key="main_pesticides")
#         item = st.selectbox("Crop", options=sorted(items), key="main_item")
#         temp = st.number_input("Average Temperature (°C)", min_value=-20.0, max_value=50.0, value=20.0, step=1.0, key="main_temp")
    
#     # Update session state
#     st.session_state.current_area = area
#     st.session_state.current_item = item

#     # Prediction button
#     col1, col2, col3 = st.columns([2, 1, 2])
#     with col2:
#         predict_button = st.button("🚀 Predict Yield", use_container_width=True, type="primary")

#     if predict_button:
#         prediction = predict_yield(area, item, year, rainfall_input, pesticides, temp)

#         if prediction is not None:
#             # Save to history
#             inputs = {
#                 'country': area,
#                 'crop': item,
#                 'year': year,
#                 'rainfall': rainfall_input,
#                 'pesticides': pesticides,
#                 'temperature': temp
#             }
#             save_prediction_history(st.session_state.username, inputs, prediction)
            
#             # Display result in the custom styled box
#             st.markdown(
#                 f"""
#                 <div class="prediction-box">
#                     <p>Predicted Yield (hg/ha)</p>
#                     <p class="value">{prediction:,.2f}</p>
#                 </div>
#                 """,
#                 unsafe_allow_html=True
#             )

#     # --- NEW FEATURE: SCENARIO COMPARISON ---
#     st.markdown("---")
#     st.subheader("🔍 Compare Different Scenarios")
    
#     st.write("See how different environmental conditions affect crop yields:")
    
#     scenario_col1, scenario_col2, scenario_col3 = st.columns(3)

#     with scenario_col1:
#         st.markdown('<div class="scenario-box">', unsafe_allow_html=True)
#         st.write("**🌧️ Current Scenario**")
#         current_rain = st.number_input("Rainfall (mm)", value=1000.0, key="current_rain")
#         current_temp = st.number_input("Temperature (°C)", value=20.0, key="current_temp")
#         st.markdown('</div>', unsafe_allow_html=True)

#     with scenario_col2:
#         st.markdown('<div class="scenario-box">', unsafe_allow_html=True)
#         st.write("**💧 More Rainfall**")
#         scenarioA_rain = st.number_input("Rainfall (mm)", value=1500.0, key="scenarioA_rain")
#         scenarioA_temp = st.number_input("Temperature (°C)", value=20.0, key="scenarioA_temp")
#         st.markdown('</div>', unsafe_allow_html=True)

#     with scenario_col3:
#         st.markdown('<div class="scenario-box">', unsafe_allow_html=True)
#         st.write("**🔥 Warmer Climate**")
#         scenarioB_rain = st.number_input("Rainfall (mm)", value=1000.0, key="scenarioB_rain")
#         scenarioB_temp = st.number_input("Temperature (°C)", value=25.0, key="scenarioB_temp")
#         st.markdown('</div>', unsafe_allow_html=True)

#     if st.button("📊 Compare Scenarios", use_container_width=True):
#         # Get current selections
#         area = st.session_state.current_area
#         item = st.session_state.current_item
#         year = 2024  # Use current year for comparison
#         pesticides = 100.0  # Standard value for comparison
        
#         # Make predictions for all scenarios
#         scenarios = {
#             'Current': (current_rain, current_temp),
#             'More Rainfall': (scenarioA_rain, scenarioA_temp),
#             'Warmer Climate': (scenarioB_rain, scenarioB_temp)
#         }
        
#         results = []
#         for scenario_name, (rain, temp) in scenarios.items():
#             try:
#                 prediction = predict_yield(area, item, year, rain, pesticides, temp)
#                 if prediction is not None:
#                     results.append({
#                         'Scenario': scenario_name,
#                         'Rainfall': rain,
#                         'Temperature': temp,
#                         'Predicted Yield': prediction
#                     })
#             except Exception as e:
#                 st.error(f"Error in scenario {scenario_name}: {e}")
        
#         if results:
#             # Display comparison table
#             st.subheader("📈 Scenario Comparison Results")
            
#             # Create a nice dataframe for display
#             display_df = pd.DataFrame(results)
#             display_df['Predicted Yield'] = display_df['Predicted Yield'].apply(lambda x: f"{x:,.2f} hg/ha")
#             st.dataframe(display_df[['Scenario', 'Rainfall', 'Temperature', 'Predicted Yield']], 
#                         use_container_width=True)
            
#             # Create comparison chart
#             fig, ax = plt.subplots(figsize=(10, 6))
#             scenarios_list = [r['Scenario'] for r in results]
#             yields_list = [r['Predicted Yield'] for r in results]
            
#             colors = ['#007BFF', '#00C49F', '#FF6B6B']
#             bars = ax.bar(scenarios_list, yields_list, color=colors, alpha=0.8)
#             ax.set_ylabel('Yield (hg/ha)', fontsize=12)
#             ax.set_title('Crop Yield Comparison Across Different Scenarios', fontsize=14, fontweight='bold')
#             ax.grid(axis='y', alpha=0.3)
            
#             # Add value labels on bars
#             for bar, value in zip(bars, yields_list):
#                 height = bar.get_height()
#                 ax.text(bar.get_x() + bar.get_width()/2., height + 0.01 * max(yields_list),
#                         f'{height:,.0f}', ha='center', va='bottom', fontweight='bold')
            
#             plt.xticks(rotation=15)
#             plt.tight_layout()
#             st.pyplot(fig)
            
#             # Show insights
#             st.subheader("💡 Insights")
#             best_scenario = max(results, key=lambda x: x['Predicted Yield'])
#             worst_scenario = min(results, key=lambda x: x['Predicted Yield'])
            
#             st.info(f"**Best scenario:** {best_scenario['Scenario']} with {best_scenario['Predicted Yield']:,.0f} hg/ha")
#             st.warning(f"**Worst scenario:** {worst_scenario['Scenario']} with {worst_scenario['Predicted Yield']:,.0f} hg/ha")

#     # --- SIDEBAR FEATURES ---
    
#     # Feature Importance
#     with st.sidebar.expander("📊 Feature Importance Analysis"):
#         if st.button("Show What Factors Matter Most"):
#             if model is not None:
#                 features = ['Year', 'Rainfall', 'Pesticides', 'Temperature', 'Country', 'Crop']
#                 fig = plot_feature_importance(model, features)
#                 st.pyplot(fig)
#                 st.caption("This shows which factors have the most influence on crop yield predictions")
#             else:
#                 st.error("Model not loaded")

#     # Prediction History
#     with st.sidebar.expander("📈 Prediction History"):
#         history = load_prediction_history(st.session_state.username)
#         if history:
#             st.write(f"📋 Last {len(history)} predictions:")
#             for i, pred in enumerate(reversed(history[-5:])):  # Show last 5
#                 with st.container():
#                     col1, col2 = st.columns([3, 2])
#                     with col1:
#                         st.write(f"**{pred['inputs']['crop']}** in {pred['inputs']['country']}")
#                     with col2:
#                         st.write(f"**{float(pred['prediction']):,.0f}** hg/ha")
#                     st.caption(f"_{pred['timestamp'][:10]}_")
#                     st.markdown("---")
            
#             # Export functionality
#             csv_data = export_predictions_to_csv(history)
#             st.download_button(
#                 label="📥 Export Full History to CSV",
#                 data=csv_data,
#                 file_name=f"crop_predictions_{st.session_state.username}.csv",
#                 mime="text/csv",
#                 use_container_width=True
#             )
            
#             if st.button("🗑️ Clear History", use_container_width=True):
#                 history_file = f"user_{st.session_state.username}_history.json"
#                 try:
#                     os.remove(history_file)
#                     st.success("History cleared!")
#                     st.rerun()
#                 except:
#                     st.error("Could not clear history")
#         else:
#             st.info("No prediction history yet. Make some predictions to see them here!")

#     # User Statistics
#     with st.sidebar.expander("👤 User Statistics"):
#         history = load_prediction_history(st.session_state.username)
#         if history:
#             total_predictions = len(history)
#             unique_crops = len(set(pred['inputs']['crop'] for pred in history))
#             unique_countries = len(set(pred['inputs']['country'] for pred in history))
            
#             st.metric("Total Predictions", total_predictions)
#             st.metric("Different Crops", unique_crops)
#             st.metric("Countries Analyzed", unique_countries)
#         else:
#             st.info("Make predictions to see your statistics!")

# else:
#     st.error("❌ Unable to load required files. Please check if 'crop_yield_model.pkl' and 'dropdown_data.json' exist in the project directory.")

# # --- FOOTER ---
# st.markdown("---")
# st.caption("🌾 Built with Machine Learning | Crop Yield Prediction System")


#moified code 2

import streamlit as st
import pickle
import pandas as pd
import json
import os
import matplotlib
import matplotlib.pyplot as plt
import datetime
import numpy as np
from database_auth import auth_guard

# Set matplotlib backend for Streamlit compatibility
matplotlib.use('Agg')

# 🔐 AUTHENTICATION GUARD - MUST BE AT TOP
auth_guard()

# --- LANGUAGE CONFIGURATION ---
LANGUAGE_TRANSLATIONS = {
    'en': {  # English
        'app_title': '🌾 Crop Yield Predictor',
        'app_subtitle': 'Provide the details below to predict the crop yield per hectare.',
        'country_label': 'Country',
        'crop_label': 'Crop',
        'year_label': 'Year',
        'rainfall_label': 'Average Rainfall (mm/year)',
        'pesticides_label': 'Pesticides (tonnes)',
        'temperature_label': 'Average Temperature (°C)',
        'predict_button': '🚀 Predict Yield',
        'predicted_yield': 'Predicted Yield (hg/ha)',
        'feature_importance': '📊 Feature Importance Analysis',
        'scenario_comparison': '🔍 Compare Different Scenarios',
        'scenario_description': 'See how different environmental conditions affect crop yields:',
        'current_scenario': '🌧️ Current Scenario',
        'more_rainfall': '💧 More Rainfall',
        'warmer_climate': '🔥 Warmer Climate',
        'compare_button': '📊 Compare Scenarios',
        'scenario_results': '📈 Scenario Comparison Results',
        'insights': '💡 Insights',
        'best_scenario': 'Best scenario',
        'worst_scenario': 'Worst scenario',
        'prediction_history': '📈 Prediction History',
        'last_predictions': 'Last predictions',
        'export_button': '📥 Export Full History to CSV',
        'clear_history': '🗑️ Clear History',
        'no_history': 'No prediction history yet. Make some predictions to see them here!',
        'user_stats': '👤 User Statistics',
        'total_predictions': 'Total Predictions',
        'different_crops': 'Different Crops',
        'countries_analyzed': 'Countries Analyzed',
        'make_predictions': 'Make predictions to see your statistics!',
        'show_importance': 'Show What Factors Matter Most',
        'importance_caption': 'This shows which factors have the most influence on crop yield predictions',
        'model_not_loaded': 'Model not loaded',
        'history_cleared': 'History cleared!',
        'clear_error': 'Could not clear history',
        'file_error': '❌ Unable to load required files. Please check if crop_yield_model.pkl and dropdown_data.json exist in the project directory.',
        'footer': '🌾 Built with Machine Learning | Crop Yield Prediction System',
        'language_label': '🌐 Choose Language',
        'login_welcome': '👋 Welcome, {username}!',
        'logout_button': 'Logout'
    },
    'hi': {  # Hindi
        'app_title': '🌾 फसल उपज भविष्यवक्ता',
        'app_subtitle': 'प्रति हेक्टेयर फसल उपज की भविष्यवाणी करने के लिए नीचे विवरण दें।',
        'country_label': 'देश',
        'crop_label': 'फसल',
        'year_label': 'वर्ष',
        'rainfall_label': 'औसत वर्षा (मिमी/वर्ष)',
        'pesticides_label': 'कीटनाशक (टन)',
        'temperature_label': 'औसत तापमान (°C)',
        'predict_button': '🚀 उपज की भविष्यवाणी करें',
        'predicted_yield': 'अनुमानित उपज (hg/ha)',
        'feature_importance': '📊 सुविधा महत्व विश्लेषण',
        'scenario_comparison': '🔍 विभिन्न परिदृश्यों की तुलना करें',
        'scenario_description': 'देखें कि विभिन्न पर्यावरणीय परिस्थितियाँ फसल उपज को कैसे प्रभावित करती हैं:',
        'current_scenario': '🌧️ वर्तमान परिदृश्य',
        'more_rainfall': '💧 अधिक वर्षा',
        'warmer_climate': '🔥 गर्म जलवायु',
        'compare_button': '📊 परिदृश्यों की तुलना करें',
        'scenario_results': '📈 परिदृश्य तुलना परिणाम',
        'insights': '💡 अंतर्दृष्टि',
        'best_scenario': 'सर्वोत्तम परिदृश्य',
        'worst_scenario': 'सबसे खराब परिदृश्य',
        'prediction_history': '📈 भविष्यवाणी इतिहास',
        'last_predictions': 'अंतिम भविष्यवाणियाँ',
        'export_button': '📥 पूरा इतिहास CSV में निर्यात करें',
        'clear_history': '🗑️ इतिहास साफ करें',
        'no_history': 'अभी तक कोई भविष्यवाणी इतिहास नहीं है। उन्हें देखने के लिए कुछ भविष्यवाणियाँ करें!',
        'user_stats': '👤 उपयोगकर्ता आँकड़े',
        'total_predictions': 'कुल भविष्यवाणियाँ',
        'different_crops': 'विभिन्न फसलें',
        'countries_analyzed': 'विश्लेषित देश',
        'make_predictions': 'अपने आँकड़े देखने के लिए भविष्यवाणियाँ करें!',
        'show_importance': 'महत्वपूर्ण कारक दिखाएं',
        'importance_caption': 'यह दिखाता है कि फसल उपज भविष्यवाणियों पर किन कारकों का सबसे अधिक प्रभाव है',
        'model_not_loaded': 'मॉडल लोड नहीं हुआ',
        'history_cleared': 'इतिहास साफ हो गया!',
        'clear_error': 'इतिहास साफ नहीं कर सका',
        'file_error': '❌ आवश्यक फ़ाइलें लोड करने में असमर्थ। कृपया जांचें कि क्या crop_yield_model.pkl और dropdown_data.json प्रोजेक्ट डायरेक्टरी में मौजूद हैं।',
        'footer': '🌾 मशीन लर्निंग के साथ निर्मित | फसल उपज भविष्यवाणी प्रणाली',
        'language_label': '🌐 भाषा चुनें',
        'login_welcome': '👋 स्वागत है, {username}!',
        'logout_button': 'लॉगआउट'
    },
    'mr': {  # Marathi
        'app_title': '🌾 पीक उत्पादन अंदाजक',
        'app_subtitle': 'प्रति हेक्टर पीक उत्पादनाचा अंदाज घेण्यासाठी खाली तपशील प्रदान करा.',
        'country_label': 'देश',
        'crop_label': 'पीक',
        'year_label': 'वर्ष',
        'rainfall_label': 'सरासरी पाऊस (मिमी/वर्ष)',
        'pesticides_label': 'कीटकनाशके (टन)',
        'temperature_label': 'सरासरी तापमान (°C)',
        'predict_button': '🚀 उत्पादनाचा अंदाज घ्या',
        'predicted_yield': 'अंदाजित उत्पादन (hg/ha)',
        'feature_importance': '📊 वैशिष्ट्य महत्त्व विश्लेषण',
        'scenario_comparison': '🔍 विविध परिस्थितींची तुलना करा',
        'scenario_description': 'विविध पर्यावरणीय परिस्थिती पीक उत्पादनावर कसा परिणाम करतात ते पहा:',
        'current_scenario': '🌧️ सध्याची परिस्थिती',
        'more_rainfall': '💧 जास्त पाऊस',
        'warmer_climate': '🔥 उबदार हवामान',
        'compare_button': '📊 परिस्थितींची तुलना करा',
        'scenario_results': '📈 परिस्थिती तुलना निकाल',
        'insights': '💡 अंतर्दृष्टी',
        'best_scenario': 'सर्वोत्तम परिस्थिती',
        'worst_scenario': 'सर्वात वाईट परिस्थिती',
        'prediction_history': '📈 अंदाज इतिहास',
        'last_predictions': 'शेवटचे अंदाज',
        'export_button': '📥 संपूर्ण इतिहास CSV मध्ये निर्यात करा',
        'clear_history': '🗑️ इतिहास साफ करा',
        'no_history': 'अद्याप कोणताही अंदाज इतिहास नाही. ते पाहण्यासाठी काही अंदाज बनवा!',
        'user_stats': '👤 वापरकर्ता तपशील',
        'total_predictions': 'एकूण अंदाज',
        'different_crops': 'विविध पिके',
        'countries_analyzed': 'विश्लेषित देश',
        'make_predictions': 'आपले तपशील पाहण्यासाठी अंदाज बनवा!',
        'show_importance': 'महत्त्वाचे घटक दाखवा',
        'importance_caption': 'हे दर्शवते की पीक उत्पादन अंदाजावर कोणत्या घटकांचा सर्वात जास्त प्रभाव आहे',
        'model_not_loaded': 'मॉडल लोड केले नाही',
        'history_cleared': 'इतिहास साफ केला!',
        'clear_error': 'इतिहास साफ करू शकलो नाही',
        'file_error': '❌ आवश्यक फाइल्स लोड करण्यात अक्षम. कृपया तपासा की crop_yield_model.pkl आणि dropdown_data.json प्रकल्प डिरेक्टरीमध्ये अस्तित्वात आहेत का.',
        'footer': '🌾 मशीन लर्निंगसह बांधले | पीक उत्पादन अंदाज प्रणाली',
        'language_label': '🌐 भाषा निवडा',
        'login_welcome': '👋 स्वागत आहे, {username}!',
        'logout_button': 'लॉगआउट'
    }
}

def get_translation(language='en'):
    """Get translations for selected language"""
    return LANGUAGE_TRANSLATIONS.get(language, LANGUAGE_TRANSLATIONS['en'])

def get_available_languages():
    """Return available languages"""
    return [
        {'code': 'en', 'name': 'English 🇺🇸', 'native': 'English'},
        {'code': 'hi', 'name': 'Hindi 🇮🇳', 'native': 'हिन्दी'},
        {'code': 'mr', 'name': 'Marathi 🇮🇳', 'native': 'मराठी'}
    ]

# Initialize language in session state
if 'language' not in st.session_state:
    st.session_state.language = 'en'

# Get current translations
t = get_translation(st.session_state.language)

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Crop Yield Predictor",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# --- CUSTOM STYLING ---
def load_css():
    """Inject custom CSS for a modern, dark theme."""
    st.markdown("""
    <style>
        /* General App Styling */
        .stApp {
            background-color: #0E1117;
            color: #FAFAFA;
        }

        /* Title */
        h1 {
            color: #FFFFFF;
            font-weight: 600;
        }

        /* Subheader */
        h2, h3, h4, h5, h6 {
            color: #E0E0E0;
        }

        /* Input Widgets */
        .stTextInput > div > div > input,
        .stNumberInput > div > div > input,
        .stSelectbox > div > div {
            background-color: #262730;
            border-radius: 0.5rem;
            border: 1px solid #4A4A4A;
            color: #FAFAFA;
        }
        
        /* Dropdown menu items */
        .st-emotion-cache-10xt3n5 {
             border-radius: 0.5rem;
        }

        /* Button Styling */
        .stButton > button {
            background-color: #007BFF;
            color: #FFFFFF;
            border: none;
            border-radius: 0.5rem;
            padding: 0.75rem 1.5rem;
            font-weight: 600;
            transition: background-color 0.3s ease;
        }
        .stButton > button:hover {
            background-color: #0056b3;
        }
        .stButton > button:focus {
            box-shadow: 0 0 0 2px #007BFF;
            outline: none;
        }
        
        /* Prediction Box Styling */
        .prediction-box {
            background-color: #262730;
            border: 1px solid #007BFF;
            border-radius: 0.75rem;
            padding: 2rem;
            text-align: center;
            margin-top: 2rem;
        }
        .prediction-box p {
            font-size: 1.25rem;
            margin-bottom: 0.5rem;
            color: #E0E0E0;
        }
        .prediction-box .value {
            font-size: 2.5rem;
            font-weight: 700;
            color: #00C49F; /* A vibrant green for the result */
        }
        
        /* Scenario Comparison Styling */
        .scenario-box {
            background-color: #1E1E1E;
            border: 1px solid #444;
            border-radius: 0.5rem;
            padding: 1rem;
            margin: 0.5rem 0;
        }
        
        /* Better font support for Hindi and Marathi */
        * {
            font-family: 'Segoe UI', 'Arial', 'Nirmala UI', 'Noto Sans', sans-serif;
        }
    </style>
    """, unsafe_allow_html=True)

load_css()

# --- LANGUAGE SELECTOR IN SIDEBAR ---
with st.sidebar:
    st.markdown("---")
    st.subheader(t['language_label'])
    
    # Display available languages
    languages = get_available_languages()
    selected_language = st.selectbox(
        "",
        options=languages,
        format_func=lambda x: f"{x['name']} - {x['native']}",
        key="language_selector"
    )
    
    # Update session state when language changes
    if selected_language['code'] != st.session_state.language:
        st.session_state.language = selected_language['code']
        st.rerun()

# Update translations after language change
t = get_translation(st.session_state.language)

# --- FILE LOADING ---
# @st.cache_resource
# def load_model(model_path='crop_yield_model.pkl'):
#     """Load the trained machine learning model and encoders."""
#     if not os.path.exists(model_path):
#         st.error(f"Model file not found at '{model_path}'. Please run the 'ml model.ipynb' notebook to generate it.")
#         return None, None, None
#     try:
#         with open(model_path, 'rb') as file:
#             data = pickle.load(file)
#         model = data['model']
#         le_area = data['le_area']
#         le_item = data['le_item']
#         return model, le_area, le_item
#     except Exception as e:
#         st.error(f"Error loading model file: {e}")
#         return None, None, None
# --- FILE LOADING ---
@st.cache_resource
def load_model(model_path='crop_yield_model.pkl.gz'):  # Change default to .gz
    """Load the trained machine learning model and encoders."""
    if not os.path.exists(model_path):
        st.error(f"Model file not found at '{model_path}'")
        return None, None, None
    try:
        # Check if file is compressed
        if model_path.endswith('.gz'):
            import gzip
            with gzip.open(model_path, 'rb') as file:
                data = pickle.load(file)
        else:
            with open(model_path, 'rb') as file:
                data = pickle.load(file)
                
        model = data['model']
        le_area = data['le_area']
        le_item = data['le_item']
        return model, le_area, le_item
    except Exception as e:
        st.error(f"Error loading model file: {e}")
        return None, None, None
@st.cache_data
def load_dropdown_data(data_path='dropdown_data.json'):
    """Load country and crop data for dropdowns."""
    if not os.path.exists(data_path):
        st.error(f"Dropdown data file not found at '{data_path}'. Please run 'generate_dropdown_data.py' to create it.")
        return None, None
    try:
        with open(data_path, 'r') as f:
            data = json.load(f)
        return data['areas'], data['items']
    except Exception as e:
        st.error(f"Error loading dropdown data file: {e}")
        return None, None

# --- NEW FEATURE FUNCTIONS ---

def plot_feature_importance(model, features):
    """Plot feature importance chart"""
    importance = model.feature_importances_
    feature_names = features
    
    # Create DataFrame for sorting
    feature_imp = pd.DataFrame({
        'feature': feature_names,
        'importance': importance
    }).sort_values('importance', ascending=True)
    
    # Create plot
    fig, ax = plt.subplots(figsize=(10, 6))
    bars = ax.barh(feature_imp['feature'], feature_imp['importance'], color='#007BFF')
    ax.set_xlabel('Feature Importance', fontsize=12)
    ax.set_title('What Factors Most Affect Crop Yield?', fontsize=14, fontweight='bold')
    ax.grid(axis='x', alpha=0.3)
    
    # Add value labels on bars
    for bar in bars:
        width = bar.get_width()
        ax.text(width + 0.01, bar.get_y() + bar.get_height()/2, 
                f'{width:.3f}', ha='left', va='center', fontsize=10)
    
    plt.tight_layout()
    return fig

def save_prediction_history(username, inputs, prediction):
    """Save prediction to user's history"""
    history_file = f"user_{username}_history.json"
    
    # Load existing history
    try:
        with open(history_file, 'r') as f:
            history = json.load(f)
    except:
        history = []
    
    # Add new prediction
    history.append({
        'timestamp': datetime.datetime.now().isoformat(),
        'inputs': inputs,
        'prediction': float(prediction)  # Convert to float for JSON serialization
    })
    
    # Keep only last 20 predictions
    history = history[-20:]
    
    # Save back to file
    with open(history_file, 'w') as f:
        json.dump(history, f, indent=2)
    
    return history

def load_prediction_history(username):
    """Load user's prediction history"""
    history_file = f"user_{username}_history.json"
    try:
        with open(history_file, 'r') as f:
            return json.load(f)
    except:
        return []

def export_predictions_to_csv(history, filename="crop_predictions.csv"):
    """Export prediction history to CSV"""
    if not history:
        return None
    
    # Convert to DataFrame
    export_data = []
    for pred in history:
        export_data.append({
            'Timestamp': pred['timestamp'],
            'Country': pred['inputs']['country'],
            'Crop': pred['inputs']['crop'],
            'Year': pred['inputs']['year'],
            'Rainfall_mm': pred['inputs']['rainfall'],
            'Pesticides_tonnes': pred['inputs']['pesticides'],
            'Temperature_C': pred['inputs']['temperature'],
            'Predicted_Yield_hg_ha': pred['prediction']
        })
    
    df = pd.DataFrame(export_data)
    csv = df.to_csv(index=False)
    return csv

# --- PREDICTION FUNCTION ---
def predict_yield(area, item, year, rainfall, pesticides, temp):
    """
    Preprocesses input and returns the predicted crop yield.
    Returns None if any encoder transform fails.
    """
    if model is None or le_area is None or le_item is None:
        st.warning("Model is not loaded. Cannot make a prediction.")
        return None
        
    try:
        # Transform categorical features
        area_encoded = le_area.transform([area])[0]
        item_encoded = le_item.transform([item])[0]

        # Create a DataFrame for prediction with the correct column names
        features = pd.DataFrame([[
            year,
            rainfall,
            pesticides,
            temp,
            area_encoded,
            item_encoded
        ]], columns=['Year', 'rainfall', 'pesticides_tonnes', 'avg_temp', 'Area_encoded', 'Item_encoded'])

        # Make prediction
        prediction = model.predict(features)[0]
        return prediction

    except ValueError as e:
        st.error(f"It seems one of the selected options ('{area}' or '{item}') was not seen during model training. Please check your data or retrain the model. Error: {e}")
        return None
    except Exception as e:
        st.error(f"An unexpected error occurred during prediction: {e}")
        return None

# --- MAIN APPLICATION ---

# Load all necessary files
model, le_area, le_item = load_model()
areas, items = load_dropdown_data()

# ✅ Only authenticated users can see below this line
st.title(t['app_title'])
st.write(t['app_subtitle'])

if model is not None and areas is not None:
    # Store current selections in session state for scenario comparison
    if 'current_area' not in st.session_state:
        st.session_state.current_area = sorted(areas)[0] if areas else "India"
    if 'current_item' not in st.session_state:
        st.session_state.current_item = sorted(items)[0] if items else "Wheat"
    
    # Create columns for a cleaner layout
    col1, col2 = st.columns(2)

    with col1:
        year = st.number_input(t['year_label'], min_value=1990, max_value=2030, value=2024, step=1)
        area = st.selectbox(t['country_label'], options=sorted(areas), key="main_area")
        rainfall_input = st.number_input(t['rainfall_label'], min_value=0.0, value=1000.0, step=50.0, key="main_rainfall")

    with col2:
        pesticides = st.number_input(t['pesticides_label'], min_value=0.0, value=100.0, step=10.0, key="main_pesticides")
        item = st.selectbox(t['crop_label'], options=sorted(items), key="main_item")
        temp = st.number_input(t['temperature_label'], min_value=-20.0, max_value=50.0, value=20.0, step=1.0, key="main_temp")
    
    # Update session state
    st.session_state.current_area = area
    st.session_state.current_item = item

    # Prediction button
    col1, col2, col3 = st.columns([2, 1, 2])
    with col2:
        predict_button = st.button(t['predict_button'], use_container_width=True, type="primary")

    if predict_button:
        prediction = predict_yield(area, item, year, rainfall_input, pesticides, temp)

        if prediction is not None:
            # Save to history
            inputs = {
                'country': area,
                'crop': item,
                'year': year,
                'rainfall': rainfall_input,
                'pesticides': pesticides,
                'temperature': temp
            }
            save_prediction_history(st.session_state.username, inputs, prediction)
            
            # Display result in the custom styled box
            st.markdown(
                f"""
                <div class="prediction-box">
                    <p>{t['predicted_yield']}</p>
                    <p class="value">{prediction:,.2f}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

    # --- NEW FEATURE: SCENARIO COMPARISON ---
    st.markdown("---")
    st.subheader(t['scenario_comparison'])
    
    st.write(t['scenario_description'])
    
    scenario_col1, scenario_col2, scenario_col3 = st.columns(3)

    with scenario_col1:
        st.markdown('<div class="scenario-box">', unsafe_allow_html=True)
        st.write(f"**{t['current_scenario']}**")
        current_rain = st.number_input("Rainfall (mm)", value=1000.0, key="current_rain")
        current_temp = st.number_input("Temperature (°C)", value=20.0, key="current_temp")
        st.markdown('</div>', unsafe_allow_html=True)

    with scenario_col2:
        st.markdown('<div class="scenario-box">', unsafe_allow_html=True)
        st.write(f"**{t['more_rainfall']}**")
        scenarioA_rain = st.number_input("Rainfall (mm)", value=1500.0, key="scenarioA_rain")
        scenarioA_temp = st.number_input("Temperature (°C)", value=20.0, key="scenarioA_temp")
        st.markdown('</div>', unsafe_allow_html=True)

    with scenario_col3:
        st.markdown('<div class="scenario-box">', unsafe_allow_html=True)
        st.write(f"**{t['warmer_climate']}**")
        scenarioB_rain = st.number_input("Rainfall (mm)", value=1000.0, key="scenarioB_rain")
        scenarioB_temp = st.number_input("Temperature (°C)", value=25.0, key="scenarioB_temp")
        st.markdown('</div>', unsafe_allow_html=True)

    if st.button(t['compare_button'], use_container_width=True):
        # Get current selections
        area = st.session_state.current_area
        item = st.session_state.current_item
        year = 2024  # Use current year for comparison
        pesticides = 100.0  # Standard value for comparison
        
        # Make predictions for all scenarios
        scenarios = {
            t['current_scenario']: (current_rain, current_temp),
            t['more_rainfall']: (scenarioA_rain, scenarioA_temp),
            t['warmer_climate']: (scenarioB_rain, scenarioB_temp)
        }
        
        results = []
        for scenario_name, (rain, temp) in scenarios.items():
            try:
                prediction = predict_yield(area, item, year, rain, pesticides, temp)
                if prediction is not None:
                    results.append({
                        'Scenario': scenario_name,
                        'Rainfall': rain,
                        'Temperature': temp,
                        'Predicted Yield': prediction
                    })
            except Exception as e:
                st.error(f"Error in scenario {scenario_name}: {e}")
        
        if results:
            # Display comparison table
            st.subheader(t['scenario_results'])
            
            # Create a nice dataframe for display
            display_df = pd.DataFrame(results)
            display_df['Predicted Yield'] = display_df['Predicted Yield'].apply(lambda x: f"{x:,.2f} hg/ha")
            st.dataframe(display_df[['Scenario', 'Rainfall', 'Temperature', 'Predicted Yield']], 
                        use_container_width=True)
            
            # Create comparison chart
            fig, ax = plt.subplots(figsize=(10, 6))
            scenarios_list = [r['Scenario'] for r in results]
            yields_list = [r['Predicted Yield'] for r in results]
            
            colors = ['#007BFF', '#00C49F', '#FF6B6B']
            bars = ax.bar(scenarios_list, yields_list, color=colors, alpha=0.8)
            ax.set_ylabel('Yield (hg/ha)', fontsize=12)
            ax.set_title('Crop Yield Comparison Across Different Scenarios', fontsize=14, fontweight='bold')
            ax.grid(axis='y', alpha=0.3)
            
            # Add value labels on bars
            for bar, value in zip(bars, yields_list):
                height = bar.get_height()
                ax.text(bar.get_x() + bar.get_width()/2., height + 0.01 * max(yields_list),
                        f'{height:,.0f}', ha='center', va='bottom', fontweight='bold')
            
            plt.xticks(rotation=15)
            plt.tight_layout()
            st.pyplot(fig)
            
            # Show insights
            st.subheader(t['insights'])
            best_scenario = max(results, key=lambda x: x['Predicted Yield'])
            worst_scenario = min(results, key=lambda x: x['Predicted Yield'])
            
            st.info(f"**{t['best_scenario']}:** {best_scenario['Scenario']} with {best_scenario['Predicted Yield']:,.0f} hg/ha")
            st.warning(f"**{t['worst_scenario']}:** {worst_scenario['Scenario']} with {worst_scenario['Predicted Yield']:,.0f} hg/ha")

    # --- SIDEBAR FEATURES ---
    
    # Feature Importance
    with st.sidebar.expander(t['feature_importance']):
        if st.button(t['show_importance']):
            if model is not None:
                features = ['Year', 'Rainfall', 'Pesticides', 'Temperature', 'Country', 'Crop']
                fig = plot_feature_importance(model, features)
                st.pyplot(fig)
                st.caption(t['importance_caption'])
            else:
                st.error(t['model_not_loaded'])

    # Prediction History
    with st.sidebar.expander(t['prediction_history']):
        history = load_prediction_history(st.session_state.username)
        if history:
            st.write(f"📋 {len(history)} {t['last_predictions'].lower()}:")
            for i, pred in enumerate(reversed(history[-5:])):  # Show last 5
                with st.container():
                    col1, col2 = st.columns([3, 2])
                    with col1:
                        st.write(f"**{pred['inputs']['crop']}** in {pred['inputs']['country']}")
                    with col2:
                        st.write(f"**{float(pred['prediction']):,.0f}** hg/ha")
                    st.caption(f"_{pred['timestamp'][:10]}_")
                    st.markdown("---")
            
            # Export functionality
            csv_data = export_predictions_to_csv(history)
            st.download_button(
                label=t['export_button'],
                data=csv_data,
                file_name=f"crop_predictions_{st.session_state.username}.csv",
                mime="text/csv",
                use_container_width=True
            )
            
            if st.button(t['clear_history'], use_container_width=True):
                history_file = f"user_{st.session_state.username}_history.json"
                try:
                    os.remove(history_file)
                    st.success(t['history_cleared'])
                    st.rerun()
                except:
                    st.error(t['clear_error'])
        else:
            st.info(t['no_history'])

    # User Statistics
    with st.sidebar.expander(t['user_stats']):
        history = load_prediction_history(st.session_state.username)
        if history:
            total_predictions = len(history)
            unique_crops = len(set(pred['inputs']['crop'] for pred in history))
            unique_countries = len(set(pred['inputs']['country'] for pred in history))
            
            st.metric(t['total_predictions'], total_predictions)
            st.metric(t['different_crops'], unique_crops)
            st.metric(t['countries_analyzed'], unique_countries)
        else:
            st.info(t['make_predictions'])

else:
    st.error(t['file_error'])

# --- FOOTER ---
st.markdown("---")
st.caption(t['footer'])