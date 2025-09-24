import streamlit as st
import math

st.set_page_config(page_title="Calculadora de Calentamiento de Moldes", layout="centered")

st.title("Calculadora de Calentamiento de Moldes")

# Entradas del usuario
altura_cm = st.number_input("Altura (cm)", min_value=1.0, value=100.0)
ancho_cm = st.number_input("Ancho (cm)", min_value=1.0, value=50.0)
profundidad_cm = st.number_input("Profundidad (cm)", min_value=1.0, value=50.0)
resistencias = st.number_input("Resistencias por placa", min_value=1, value=4)
placas = st.number_input("Placas de calefacción", min_value=1, value=2)
potencia = st.number_input("Potencia por resistencia (W)", min_value=1.0, value=1000.0)
temp_final_f = st.number_input("Temperatura final (°F)", value=200.0)

# Constantes
densidad = 7870  # kg/m^3
c = 480          # J/(kg*K)
temp_inicial_c = 25

# Botón para calcular
if st.button("Calcular"):
    # Convertir dimensiones a metros
    altura_m = altura_cm / 100
    ancho_m = ancho_cm / 100
    profundidad_m = profundidad_cm / 100

    # Convertir temperatura a Celsius
    temp_final_c = (temp_final_f - 32) / 1.8

    if temp_final_c <= temp_inicial_c:
        st.error("La temperatura final debe ser mayor que 25 °C")
    else:
        # Cálculos
        volumen = altura_m * ancho_m * profundidad_m
        masa = volumen * densidad
        delta_t = temp_final_c - temp_inicial_c
        energia = masa * c * delta_t
        potencia_total = resistencias * placas * potencia
        tiempo_horas = math.ceil(energia / potencia_total / 3600)
        temp_final_c_redondeada = math.ceil(temp_final_c)

        # Mostrar resultado
        st.success(f"Tiempo estimado: {tiempo_horas} horas")
        st.info(f"Temperatura setpoint del horno: {temp_final_c_redondeada} °C")
