import streamlit as st
import pandas as pd
import numpy as np

st.title('Empresas de Manufaturas')
dados = st.file_uploader('Carregar Arquivo da Empresa', type=['csv'])
if dados is not None:
    df = pd.read_csv(dados)
else:
    df = pd.DataFrame(columns=['Data', 'Turno', 'Máquina', 'Peças Produzidas', 'Peças Defeituosas'])
st.dataframe(df)
formulario = st.sidebar.form('Novas entradas', clear_on_submit=True)
data = formulario.date_input('Data')
turno = formulario.selectbox('Turno', ['Manhã', 'Tarde', 'Noite'])
maquina = formulario.selectbox('Máquina', ['Manual','Semiautomatica','Automatica'])
pecas_produzidas = formulario.number_input('Peças Produzidas', min_value=0, step=1)
pecas_defeituosas = formulario.number_input('Peças Defeituosas', min_value=0, step=1)
total = formulario.number_input('Total',min_value=0, step=1)
bt1 = formulario.form_submit_button('Enviar')
if bt1:
    total = [pecas_produzidas - pecas_defeituosas]
    novo = pd.DataFrame({
        'Data': [data],
        'Turno': [turno],
        'Máquina': [maquina],
        'Peças Produzidas': [pecas_produzidas],
        'Peças Defeituosas': [pecas_defeituosas],
        'Total':[total]})
    
    df = pd.concat([df, novo], ignore_index=True)
    st.dataframe(df)
    df.to_csv('C:/Users/LAB-10/Desktop/bh noite/Empresa.csv', index=False)
    st.success('Adicionado.')

if not df.empty:
    st.subheader('Produção Diária por Máquina')
    df['Data'] = pd.to_datetime(df['Data'])
    grafico1 = df.groupby(['Data', 'Máquina'])['Peças Produzidas'].sum().unstack(fill_value=0)
    st.bar_chart(grafico1)


    
