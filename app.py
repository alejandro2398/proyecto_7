import pandas as pd
import plotly.graph_objects as go  # Importación de plotly.graph_objects como go
import streamlit as st
st.header('Análisis de anuncios de venta de vehículos')
car_data = pd.read_csv('data/vehicles_us.csv')

# Crear un checkbox para el grafico de dispersion
hist_checkbox = st.checkbox('Construir histograma')

scatter_checkbox = st.checkbox('Construir grafico de dispersion')
# Lógica a ejecutar cuando se hace clic en el checkbox hist
if hist_checkbox:
    # Escribir un mensaje en la aplicación
    st.write('Creación de un histograma para el conjunto de datos de anuncios de venta de coches')

    # Crear un histograma utilizando plotly.graph_objects
    # Se crea una figura vacía y luego se añade un rastro de histograma
    fig = go.Figure(data=[go.Histogram(x=car_data['odometer'])])

    # Opcional: Puedes añadir un título al gráfico si lo deseas
    fig.update_layout(title_text='Distribución del Odómetro')

    # Mostrar el gráfico Plotly interactivo en la aplicación Streamlit
    # 'use_container_width=True' ajusta el ancho del gráfico al contenedor
    st.plotly_chart(fig, use_container_width=True)



    #logica cuando se hace click en el checkbox
if scatter_checkbox:
        # Escribe mensaje en la aplicacion
    st.write('Creacion de grafico de dispersión para el conjunto de datos de anuncio de ventas de coche')
        #Crear un scatter plot (grafico de dispersion) utilizando plotly.graph_objects
    fig2 = go.Figure(data=[go.Scatter(x=car_data['odometer'], y=car_data['price'], mode='markers')])

        # Se añade un título al gráfico si lo deseas
    fig2.update_layout(title_text='Dispercion del odometro vs precio')

        # Mostrar el gráfico Plotly interactivo en la aplicación Streamlit
    st.plotly_chart(fig2, use_container_width=True)

