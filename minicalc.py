import streamlit as st
import pandas as pd

st.set_page_config(page_title="Calculadora Inteligente Estudiantil", layout="wide")


st.markdown("""
    <style>
    [data-testid="stMetricValue"] {
        font-size: 28px;
    }
    .main {
        background-color: #1e1e1e;
    }
    div[data-testid="stExpander"] {
        border: none !important;
        box-shadow: none !important;
    }
    </style>
    """, unsafe_allow_html=True)

st.title(" Calculadora de Presupuesto Estudiantil")
st.write("Gestiona tus gastos mensuales y toma mejores decisiones financieras.")


col_form, col_stats = st.columns([1, 2], gap="large")

with col_form:
    with st.form("budget_form"):
        st.subheader("Ingresa tus datos")
        ingresos = st.number_input("Ingresos Totales (Lps)", min_value=0.0, step=10.0)
        alquiler = st.number_input("Alquiler/Residencia (Lps)", min_value=0.0, step=10.0)
        comida = st.number_input("Alimentación (Lps)", min_value=0.0, step=10.0)
        transporte = st.number_input("Transporte (Lps)", min_value=0.0, step=5.0)
        ocio = st.number_input("Ocio/Varios (Lps)", min_value=0.0, step=5.0)
        
        submitted = st.form_submit_button("Calcular Balance")

with col_stats:
    if submitted:
        if ingresos == 0:
            st.error("Por favor, ingresa un monto de ingresos válido.")
        else:
            gastos_totales = alquiler + comida + transporte + ocio
            balance = ingresos - gastos_totales
            porcentaje_ahorro = (balance / ingresos) * 100 if balance > 0 else 0

           
            m1, m2, m3 = st.columns(3)
            m1.metric("Ingresos", f"Lps {ingresos:,.2f}")
            m2.metric("Gastos Totales", f"Lps {gastos_totales:,.2f}", delta=f"-{gastos_totales:,.2f}", delta_color="inverse")
            m3.metric("Balance Neto", f"Lps {balance:,.2f}", delta=f"{balance:,.2f}")

           
            data = {
                "Categoría": ["Ingresos", "Gastos Fijos", "Gastos Variables", "Balance Neto"],
                "Monto (Lps)": [ingresos, (alquiler + comida), (transporte + ocio), balance]
            }
            df = pd.DataFrame(data)
            
            st.subheader("📊 Detalle de Movimientos")
            st.dataframe(df, use_container_width=True)

         
            st.subheader("💡 Análisis y Consejos")
            if balance > 0:
                st.success(f"¡Buen trabajo! Tienes un saldo positivo de Lps {balance:,.2f}.")
                st.info(f"Estás ahorrando el {porcentaje_ahorro:.1f}% de tus ingresos. ¡Sigue así!")
            elif balance == 0:
                st.warning("Tu balance es cero. Estás viviendo al límite, intenta reducir gastos variables.")
            else:
                st.error(f"Alerta: Tienes un déficit de Lps {abs(balance):.2f}.")
                st.write("Sugerencia: Reduce gastos de ocio o busca ingresos extra para equilibrar tus finanzas.")
    else:
        st.info("Ingresa tus datos en el formulario de la izquierda para generar el análisis.")