import streamlit as st
import pandas as pd
import random
from sklearn.ensemble import RandomForestRegressor

# create small dataset
data = []
for i in range(300):
    age = random.randint(18,50)
    weight = random.randint(50,90)
    height = random.randint(150,190)
    steps = random.randint(1000,15000)

    calories = 10*weight + 6.25*height - 5*age + steps*0.02
    data.append([age,weight,height,steps,calories])

df = pd.DataFrame(data,columns=["age","weight","height","steps","calories"])

X = df[["age","weight","height","steps"]]
y = df["calories"]

model = RandomForestRegressor()
model.fit(X,y)

st.title("Fitness Calorie Predictor")

age = st.number_input("Age",18,60)
weight = st.number_input("Weight (kg)",40,120)
height = st.number_input("Height (cm)",140,210)
steps = st.number_input("Daily Steps",0,20000)

if st.button("Predict Calories"):
    pred = model.predict([[age,weight,height,steps]])
    st.success(f"Recommended Calories: {int(pred[0])}")
