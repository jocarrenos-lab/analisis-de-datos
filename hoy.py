import pandas as pd
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
st.set_page_config(layout="centered",
                     page_title="Talento Teach",
                     page_icon=":bar_chart:")
 
st.title("Analisis de datos con Python")
st.markdown("Hola mundo")


t1, t2=st.columns([0.3,0.7])
t1.image("prueba_imagen.png", width=700)
t2.markdown("Estoy aprendiendo")

steps=st.tabs(["pestaña 1","pestaña 2",r"pestaña $\sqrt{9}$" ])
              
with steps[0]:
    st.write("contenidpo de la pestaña 1")
with steps[1]:
    st.title("pestaña 2")
with steps[2]:
    df=pd.DataFrame({
        "A":[1,2,3],
        "B":[4,5,6],
        "C":[7,8,9]})
    st.dataframe(df)

    fig,ax=plt.subplots()
    ax=sns.barplot(x=["A","B","C"],y=[1,2,3],ax=ax)
    st.pyplot(fig)



