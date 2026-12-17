import streamlit as st

st.title("Python por Analytics Ed. 65")

st.sidebar.image("DMC.png", width = 200)
st.sidebar.title("Parámetros")

st.write("Elaborado por: Sandy Carbajal")
st.image("Python_logo.png", width = 300)

modulo = st.sidebar.selectbox("Seleecione un módulo", ["Listas", "Arreglos", "Funciones","POO"])

if modulo == "Listas":
  inicio_lista = st.number_input ("Ingrese el valor inicial del rango de su lista", value = 0)
  fin_lista = st.number_input ("Ingrese el valor final del rango de su lista", value = 10)
  lista = list(range(inicio_lista, fin_lista))
  st.write(lista)

elif modulo == "Arreglos":
  st.write ("Se encuentra en el Módulo Arreglos")

elif modulo == "Funciones":
  st.write ("Se encuentra en el Módulo Funciones")

else:
  st.write ("Se encuentra en el Módulo POO")

