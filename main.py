import streamlit as st
from controllers.archivos import leer_archivo
from controllers.calculo_pk import calcular_pk
from controllers.traza import armar_traza
from controllers.pk_interpolaco import pk_interpolado

st.title('GPS - Cálculo de PK')

archivo = 'gps_sarmiento.xlsx'  # o CSV


try:
    df = leer_archivo(archivo)
    st.write(f"Puntos cargados: {len(df)}")

    puntos = len(df)
    st.write('Ingresa las coordenadas del punto a consultar')
    lat = st.number_input('Latitud', format="%.8f")
    lon = st.number_input('Longitud', format="%.8f")

    if st.button('Calcular PK'):
        traza = armar_traza(df, puntos)
        # pk_m, coords_proyectadas = calcular_pk(traza, lat, lon)
        pk_m, coords_proyectadas = pk_interpolado(df, lat, lon)

        st.success(f"Coordenadas proyectadas: {coords_proyectadas}")
        st.success(f"PK aproximado: {pk_m:.2f} m → PK {int(pk_m // 1000)}+{int(pk_m % 1000):03d}")
        st.info(f"Longitud total de la traza: {traza.length:.2f} m")

except FileNotFoundError:
    st.warning("No se pudo cargar el archivo. Verifica la ruta.")
except Exception as e:
    st.error(f"Error al leer el archivo: {e}")

