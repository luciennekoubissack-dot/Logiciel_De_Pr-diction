import numpy as np
import streamlit as st
import pickle
import time
from sklearn.preprocessing import LabelEncoder


#chargement du modèle 
with open('reg.plk', 'rb') as file : 
    model = pickle.load(file)
#Titre et mise en page 
st.set_page_config(page_title = " Prédicteurs de charges ")
st.title("Prédicteur des charges ")
st.markdown("Remplis les informations ci dessus")


#Ajout d'animations 
with st.spinner("Chargement du modèle..."):
    time.sleep(2)   
   
#Entrées des utilisateurs 
col1,col2 = st.columns(2)
with col1 :
    age = st.slider('Age', 18 , 100 , 30)
with col2 :
    sex = st.slider('Sexe',['Male', 'Female'])

col3,col4 = st.columns(2)
with col3 :
    bmi = st.number_input("BMI (indice de masse corporelle)",10, 50.0, 25.0)  
with col4 :
    children = st.slider('Nombre d\'enfants', 0, 5, 0)    

col5, col6 = st.columns(2)
with col5 :
    smoker = st.selector('Fumeur', ['Yes', 'No'])  
with col6 :
    region = st.selectbox('Région', ['Northeast', 'Northwest', 'Southeast', 'Southwest'])        

sex_encoded = 1 if sex =='Male' else 0
smoker_encoded =1 if smoker == 'Yes' else 0
region_encoded = region_dict[region]

#préparation des données 
input_data = np.array([[age, sex_encoded, bmi, children, smoker_encoded, region_encoded]])

#prédiction 
if st.button("Prédire"):
    with st.spinner('calcul en cours'):
        prediction = model.predict(input_data)
        time.sleep(1)
    st.success("Prédiction réussie")
    st.markdown(f"Les charges médicales sont :**{prediction[0]: 2f}**")    

