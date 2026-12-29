import streamlit as st
import numpy as np
import libreria_funciones as lf

# Crea 2 columnas: la primera es 3 veces más ancha que la segunda
col1, col2 = st.columns([3, 2], vertical_alignment="center")

with col1:
    st.title("Especialización en Python por Analytics Ed. 65")

with col2:
    st.image("Python_logo.png", width=300)

st.sidebar.image("DMC.png", width = 200)
st.sidebar.title("Parámetros")

st.write("Elaborado por: Sandy Giulianna Carbajal Orihuela")
st.write("2027")
st.image("Python_logo.png", width = 300)

modulo = st.sidebar.selectbox("Seleecione un módulo", ["Ejercicio 1", "Ejercicio 2", "Ejercicio 3","Ejercicio 4"])

if modulo == "Ejercicio 1":
  inicio_lista = st.number_input ("Ingrese el valor inicial del rango de su lista", value = 0)
  fin_lista = st.number_input ("Ingrese el valor final del rango de su lista", value = 10)
  lista = list(range(inicio_lista, fin_lista))
  st.write(lista)

elif modulo == "Ejercicio 2":
  st.write ("Se encuentra en el Módulo Arreglos")
  inicio_arreglo = st.number_input ("Ingrese el valor inicial del rango de su arreglo",  min_value=0, max_value=100, value = 0)
  fin_arreglo = st.number_input ("Ingrese el valor final del rango de su arreglo",  min_value=0, max_value=1000, value = 10)
  step_arreglo = st.slider("Seleccione el step de su arreglo", min_value=0, max_value=10, value=1)
  arreglo = np.arange(inicio_arreglo, fin_arreglo, step_arreglo)
  st.write(arreglo)

elif modulo == "Ejercicio 3":
  st.write ("Se encuentra en el Módulo Funciones")

  costo = st.number_input("Ingrese el costo base", value = 70)
  margen = st.number_input("Ingrese el margen_ganancia_pct", value = 20)
  descuento = st.number_input("Ingrese el descuento_pct", value = 3)
  iva = st.number_input("Ingrese el iva_pct", value = 12)

  precio_final = lf.precio_venta_final(costo, margen, descuento, iva)
  st.write (precio_final)


else:
  st.write ("Se encuentra en el Ejercicio 4")
