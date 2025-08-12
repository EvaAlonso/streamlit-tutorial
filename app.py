import streamlit as st
import pandas as pd

df = pd.read_csv("results.csv")

def main():
  st.header("Esto para que lo vea Miller")
  
  
  
  st.title("Curso de Streamlit")
  st.header("Esto es un encabezado")
  st.subheader("Esto es un sub encabezado")
  st.text("Esto es un texto")
  nombre = "Eva"
  st.write(f"Hola, {nombre}!")
  st.markdown("## Esto es un texto en **Markdown**")
  
  st.success("Esto es un mensaje de éxito")
  st.warning("Esto es una advertencia")
  st.info("Esto es un mensaje informativo")
  st.error("Esto es un mensaje de error")
  st.exception("Esto es una excepción")
  
  st.write("¡Hola, Streamlit!")
  st.write(1 + 2)

  st.title("Resultados de la Euro 2024")
  st.header("DataFrame de Resultados")
  st.dataframe(df)
  #st.table(df) #muestra la tabla completa
if __name__ == "__main__":
  main()