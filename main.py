import streamlit as st
from fpdf import FPDF
from io import BytesIO

st.set_page_config(layout="wide", page_title="Evaluación de Riesgo de Incendio - MESERI", page_icon="🔥")

st.markdown("""
    <style>
    label, .stSelectbox label, .stSlider label, .stTextInput label, p { font-size: 20px !important; font-weight: 500 !important; }
    .stSelectbox div div, .stTextInput div div input { font-size: 18px !important; }
    .block-container { padding-top: 1.5rem; padding-bottom: 1rem; }
    .subtotal-box { border: 2px solid black; padding: 8px; font-size: 1.5rem; font-weight: bold; text-align: center; margin-top: 10px; background-color: #f1f3f5; }
    </style>
""", unsafe_allow_html=True)

# --- ENCABEZADO PRINCIPAL DE LA APLICACIÓN ---
st.markdown("<h2 style='text-align: center; font-weight: bold; margin-bottom: 0px;'>EVALUACIÓN DE RIESGO DE INCENDIO - MÉTODO MESERI</h2>", unsafe_allow_html=True)
st.markdown("<h4 style='text-align: center; font-style: italic; color: #4A5568; margin-top: 0px;'>Autor: Ing. Pedro Jara Palomino</h4>", unsafe_allow_html=True)
st.markdown("<br>", unsafe_allow_html=True)

col_h1, col_h2, col_h3 = st.columns(3)
with col_h1: razon_social = st.text_input("Razón Social", value="")
with col_h2: direccion = st.text_input("Dirección", value="")
with col_h3: zona_evaluada = st.text_input("Zona Evaluada", value="")

col_h4, col_h5 = st.columns(2)
with col_h4: nombre_evaluador = st.text_input("Nombre del Evaluador", value="")
with col_h5: fecha_evaluacion = st.text_input("Fecha de Evaluación", value="")

st.markdown("<hr style='border: 1px solid black;'>", unsafe_allow_html=True)

col_izq, col_der = st.columns(2)

with col_izq:
    st.markdown("<h4 style='background-color: black; color: white; text-align: center; padding: 5px; margin:0;'>FACTOR DE INSTALACIONES (X)</h4>", unsafe_allow_html=True)
    st.markdown("<br><b style='text-decoration: underline; font-size:22px;'>CONSTRUCCIÓN</b>", unsafe_allow_html=True)
    
    num_pisos = st.selectbox("Nº de pisos / Altura (E11)", ["1 o 2 pisos (menor de 6 m.)", "3, 4, o 5 pisos (entre 6 y 15 m.)", "6, 7, 8 o 9 pisos (entre 15 y 28 m.)", "10 o más pisos (más de 28 m.)"], index=1)
    p_pisos = {"1 o 2 pisos (menor de 6 m.)": 3, "3, 4, o 5 pisos (entre 6 y 15 m.)": 2, "6, 7, 8 o 9 pisos (entre 15 y 28 m.)": 1, "10 o más pisos (más de 28 m.)": 0}[num_pisos]
    
    superficie = st.selectbox("Superficie mayor sector incendios (E16)", ["de 0 a 500 m²", "de 501 a 1500 m²", "de 1501 a 2500 m²", "de 2501 a 3500 m²", "de 3501 a 4500 m²", "más de 4500 m²"], index=2)
    p_superficie = {"de 0 a 500 m²": 5, "de 501 a 1500 m²": 4, "de 1501 a 2500 m²": 3, "de 2501 a 3500 m²": 2, "de 3501 a 4500 m²": 1, "más de 4500 m²": 0}[superficie]
    
    resistencia = st.selectbox("Resistencia al Fuego (E23)", ["Resistente al fuego (hormigón)", "No combustible (metálica)", "Combustible (madera)"], index=0)
    p_resistencia = {"Resistente al fuego (hormigón)": 10, "No combustible (metálica)": 5, "Combustible (madera)": 0}[resistencia]
    
    falsos_techos = st.selectbox("Falsos Techos (E27)", ["Sin falsos techos", "Con falsos techos incombustibles", "Con falsos techos combustibles"], index=1)
    p_techos = {"Sin falsos techos": 5, "Con falsos techos incombustibles": 3, "Con falsos techos combustibles": 0}[falsos_techos]

    st.markdown("<br><b style='text-decoration: underline; font-size:22px;'>FACTORES DE SITUACIÓN</b>", unsafe_allow_html=True)
    bomberos = st.selectbox("Distancia de los Bomberos (E32)", ["menor de 5 km / 5 min.", "entre 5 y 10 km / 5 y 10 min.", "entre 10 y 15 km / 10 y 15 min.", "entre 15 y 25 km / 15 y 25 min.", "más de 25 km / 25 min."], index=1)
    p_bomberos = {"menor de 5 km / 5 min.": 10, "entre 5 y 10 km / 5 y 10 min.": 8, "entre 10 y 15 km / 10 y 15 min.": 6, "entre 15 y 25 km / 15 y 25 min.": 2, "más de 25 km / 25 min.": 0}[bomberos]
    
    accesibilidad = st.selectbox("Accesibilidad de edificios (E38)", ["Buena", "Media", "Mala", "Muy mala"], index=1)
    p_accesibilidad = {"Buena": 5, "Media": 3, "Mala": 1, "Muy mala": 0}[accesibilidad]

    st.markdown("<br><b style='text-decoration: underline; font-size:22px;'>PROCESOS Y FACTORES INTERNOS</b>", unsafe_allow_html=True)
    activacion = st.selectbox("Peligro de activación (E44)", ["Bajo", "Medio", "Alta"], index=1)
    p_activacion = {"Bajo": 10, "Medio": 5, "Alta": 0}[activacion]
    
    carga_termica = st.selectbox("Carga Térmica (E48)", ["Bajo (Menor a 160 000 Kcal/m²)", "Medio (Entre 160 000 y 340 000 Kcal/m²)", "Alto (Mayor a 340 000 Kcal/m²)"], index=1)
    p_carga = {"Bajo (Menor a 160 000 Kcal/m²)": 10, "Medio (Entre 160 000 y 340 000 Kcal/m²)": 5, "Alto (Mayor a 340 000 Kcal/m²)": 0}[carga_termica]
    
    combustibilidad = st.selectbox("Combustibilidad (E52)", ["Baja", "Media", "Alta"], index=1)
    p_combustibilidad = {"Baja": 5, "Media": 3, "Alta": 0}[combustibilidad]
    
    orden = st.selectbox("Orden y Limpieza (E56)", ["Buena", "Media", "Mala"], index=1)
    p_orden = {"Buena": 10, "Media": 5, "Mala": 0}[orden]
    
    almacenamiento = st.selectbox("Almacenamiento en Altura (E60)", ["menor de 2 m.", "entre 2 y 4 m.", "más de 6 m."], index=1)
    p_almacenamiento = {"menor de 2 m.": 3, "entre 2 y 4 m.": 2, "más de 6 m.": 0}[almacenamiento]
    
    concentracion = st.selectbox("Factor de concentración $/m² (E65)", ["menor de 500", "entre 500 y 1500", "más de 1500"], index=1)
    p_concentracion = {"menor de 500": 3, "entre 500 y 1500": 2, "más de 1500": 0}[concentracion]
with col_der:
    st.markdown("<h4 style='background-color: black; color: white; text-align: center; padding: 5px; margin:0;'>DESTRUCTIBILIDAD Y PROTECCIÓN (Y)</h4>", unsafe_allow_html=True)
    st.markdown("<br><b style='text-decoration: underline; font-size:22px;'>DESTRUCTIBILIDAD</b>", unsafe_allow_html=True)
    
    p_calor = st.selectbox("Por calor (K11)", ["Baja (10 pts)", "Media (5 pts)", "Alta (0 pts)"], index=1)
    val_calor = {"Baja (10 pts)": 10, "Media (5 pts)": 5, "Alta (0 pts)": 0}[p_calor]
    
    p_humo = st.selectbox("Por humo (K15)", ["Baja (10 pts)", "Media (5 pts)", "Alta (0 pts)"], index=1)
    val_humo = {"Baja (10 pts)": 10, "Media (5 pts)": 5, "Alta (0 pts)": 0}[p_humo]
    
    p_corrosion = st.selectbox("Por corrosión (K19)", ["Baja (10 pts)", "Media (5 pts)", "Alta (0 pts)"], index=1)
    val_corrosion = {"Baja (10 pts)": 10, "Media (5 pts)": 5, "Alta (0 pts)": 0}[p_corrosion]
    
    p_agua = st.selectbox("Por Agua (K23)", ["Baja (10 pts)", "Media (5 pts)", "Alta (0 pts)"], index=1)
    val_agua = {"Baja (10 pts)": 10, "Media (5 pts)": 5, "Alta (0 pts)": 0}[p_agua]

    st.markdown("<br><b style='text-decoration: underline; font-size:22px;'>PROPAGABILIDAD</b>", unsafe_allow_html=True)
    prop_vertical = st.selectbox("Propagabilidad Vertical (K28)", ["Baja (5 pts)", "Media (3 pts)", "Alta (0 pts)"], index=1)
    val_vertical = {"Baja (5 pts)": 5, "Media (3 pts)": 3, "Alta (0 pts)": 0}[prop_vertical]
    prop_horizontal = st.selectbox("Propagabilidad Horizontal (K32)", ["Baja (5 pts)", "Media (3 pts)", "Alta (0 pts)"], index=1)
    val_horizontal = {"Baja (5 pts)": 5, "Media (3 pts)": 3, "Alta (0 pts)": 0}[prop_horizontal]

    st.markdown("<br><b style='text-decoration: underline; font-size:22px;'>FACTORES DE PROTECCIÓN (Vigilancia)</b>", unsafe_allow_html=True)
    v_ext = st.selectbox("Extintores portátiles (EXT - K39)", ["Sin Vigilancia (SV)", "Con Vigilancia (CV)", "No cuenta con el sistema"], index=1)
    extintores = {"Sin Vigilancia (SV)": 1, "Con Vigilancia (CV)": 2, "No cuenta con el sistema": 0}[v_ext]
    v_bie = st.selectbox("Bocas de incendio equipadas (BIE - K40)", ["Sin Vigilancia (SV)", "Con Vigilancia (CV)", "No cuenta con el sistema"], index=1)
    bie = {"Sin Vigilancia (SV)": 2, "Con Vigilancia (CV)": 4, "No cuenta con el sistema": 0}[v_bie]
    v_che = st.selectbox("Columnas hidratantes exteriores (CHE - K41)", ["Sin Vigilancia (SV)", "Con Vigilancia (CV)", "No cuenta con el sistema"], index=1)
    che = {"Sin Vigilancia (SV)": 2, "Con Vigilancia (CV)": 4, "No cuenta con el sistema": 0}[v_che]
    v_dte = st.selectbox("Detección automática (DTE - K42)", ["Sin Vigilancia (SV)", "Con Vigilancia (CV)", "No cuenta con el sistema"], index=1)
    dte = {"Sin Vigilancia (SV)": 0, "Con Vigilancia (CV)": 4, "No cuenta con el sistema": 0}[v_dte]
    v_roc = st.selectbox("Rociadores automáticos (ROC - K43)", ["Sin Vigilancia (SV)", "Con Vigilancia (CV)", "No cuenta con el sistema"], index=1)
    roc = {"Sin Vigilancia (SV)": 5, "Con Vigilancia (CV)": 4, "No cuenta con el sistema": 0}[v_roc]
    v_ife = st.selectbox("Extinción por agentes gaseosos (IFE - K44)", ["Sin Vigilancia (SV)", "Con Vigilancia (CV)", "No cuenta con el sistema"], index=1)
    ife = {"Sin Vigilancia (SV)": 2, "Con Vigilancia (CV)": 4, "No cuenta con el sistema": 0}[v_ife]

subtotal_x = (p_pisos + p_superficie + p_resistencia + p_techos + p_bomberos + p_accesibilidad + p_activacion + p_carga + p_combustibilidad + p_orden + p_almacenamiento + p_concentracion + val_calor + val_humo + val_corrosion + val_agua + val_vertical + val_horizontal)
subtotal_y = extintores + bie + che + dte + roc + ife

with col_izq: st.markdown(f"<div class='subtotal-box'>SUBTOTAL (X) = {subtotal_x}</div>", unsafe_allow_html=True)
with col_der: st.markdown(f"<div class='subtotal-box'>SUBTOTAL (Y) = {subtotal_y}</div>", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)
opcion_bci = st.selectbox("El Local Cuenta con Brigada Contra Incendios", ["SI", "NO"], index=0)
puntos_bci = 1 if opcion_bci == "SI" else 0

resultado_p = ((5 * subtotal_x) / 120) + ((5 * subtotal_y) / 22) + puntos_bci

st.markdown("<br><hr style='border: 1px solid black;'>", unsafe_allow_html=True)
st.markdown("<h3 style='text-align: center; font-weight: bold;'>TABLA DE RESULTADOS MESERI</h3>", unsafe_allow_html=True)

# === NUEVA LÓGICA DE CLASIFICACIÓN DE NIVELES DE RIESGO SOLICITADA ===
if resultado_p > 8:
    estado = "RIESGO DE INCENDIO MUY BAJO"
    desc = "El local cuenta con excelentes coeficientes de diseño estructural y sistemas de protección contra incendios de alta confiabilidad."
    color, text_color = "#d4edda", "#155724" # Verde
elif 5 <= resultado_p <= 8:
    estado = "RIESGO DE INCENDIO BAJO"
    desc = "Cumple adecuadamente con las exigencias del entorno evaluado reduciendo las probabilidades críticas de propagación."
    color, text_color = "#d1ecf1", "#0c5460" # Celeste
elif 3 <= resultado_p < 5:
    estado = "RIESGO DE INCENDIO ALTO"
    desc = "Se detectan deficiencias importantes en los factores de protección o altas cargas del entorno. Requiere atención."
    color, text_color = "#fff3cd", "#856404" # Naranja
else:
    estado = "RIESGO DE INCENDIO MUY ALTO"
    desc = "Escenario altamente peligroso. Coeficientes deficientes que exponen de forma inminente la integridad del local y del personal."
    color, text_color = "#f8d7da", "#721c24" # Rojo

col_r1, col_r2 = st.columns(2)
with col_r1: 
    st.markdown(f"<div style='border: 3px solid black; padding: 35px; text-align: center; background-color: white;'><span style='font-size: 1.3rem; font-weight: bold;'>Valor del Coeficiente de Protección (P)</span><br><span style='font-size: 4.2rem; font-weight: bold; color: #D32F2F;'>{resultado_p:.2f}</span></div>", unsafe_allow_html=True)
with col_r2: 
    st.markdown(f"<div style='border: 3px solid black; padding: 20px; background-color: {color}; color: {text_color}; height: 100%;'><span style='font-size: 1.1rem; font-weight: bold;'>Calificación del Riesgo:</span><h2 style='margin: 5px 0; font-weight: bold; color: {text_color}; font-size: 24px;'>{estado}</h2><p style='font-size: 1.2rem; margin-top: 5px; font-weight: normal !important;'>{desc}</p></div>", unsafe_allow_html=True)

# --- CONFIGURACIÓN DE IMPRESIÓN ADAPTADA A LOS NUEVOS NIVELES ---
def generar_reporte_pdf():
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 10, "EVALUACIÓN DE RIESGO DE INCENDIO - MÉTODO MESERI", ln=True, align="C")
    pdf.set_font("Arial", "I", 12)
    pdf.cell(0, 10, "Autor: Ing. Pedro Jara Palomino", ln=True, align="C")
    pdf.ln(5)
    
    pdf.set_font("Arial", "B", 11)
    pdf.cell(0, 8, "1. DATOS GENERALES DEL PROYECTO", ln=True)
    pdf.set_font("Arial", "", 10)
    pdf.cell(95, 6, f"Razón Social: {razon_social if razon_social else '---'}", border=1)
    pdf.cell(95, 6, f"Dirección: {direccion if direccion else '---'}", border=1, ln=True)
    pdf.cell(60, 6, f"Zona Evaluada: {zona_evaluada if zona_evaluada else '---'}", border=1)
    pdf.cell(70, 6, f"Nombre del Evaluador: {nombre_evaluador if nombre_evaluador else '---'}", border=1)
    pdf.cell(60, 6, f"Fecha de Eval.: {fecha_evaluacion if fecha_evaluacion else '---'}", border=1, ln=True)
    pdf.ln(5)
    
    pdf.set_font("Arial", "B", 11)
    pdf.cell(0, 8, "2. RESUMEN DE COEFICIENTES METÓDICOS", ln=True)
    pdf.set_font("Arial", "", 10)
    pdf.cell(95, 6, f"Subtotal Factores de Instalaciones (X): {subtotal_x}", border=1)
    pdf.cell(95, 6, f"Subtotal Factores de Protección (Y): {subtotal_y}", border=1, ln=True)
    pdf.cell(190, 6, f"Cuenta con Brigada Contra Incendios (BCI): {opcion_bci}", border=1, ln=True)
    pdf.ln(5)
    
    pdf.set_font("Arial", "B", 11)
    pdf.cell(0, 8, "3. CONCLUSIÓN Y CALIFICACIÓN FINAL DEL RIESGO", ln=True)
    pdf.set_font("Arial", "B", 13)
    pdf.cell(0, 8, f"VALOR DEL COEFICIENTE DE PROTECCIÓN (P) = {resultado_p:.2f}", ln=True)
    pdf.cell(0, 8, f"CALIFICACIÓN DEL RIESGO: {estado}", ln=True)
    pdf.set_font("Arial", "", 10)
    pdf.multi_cell(0, 5, f"Dictamen Técnico: {desc}", border=1)
    pdf.ln(5)
    
    pdf.set_font("Arial", "B", 10)
    pdf.cell(0, 6, "4. OBSERVACIONES GENERALES DE CONTROL", ln=True)
    pdf.set_font("Arial", "", 9)
    pdf.multi_cell(0, 5, "Cada vez que se hacen mejoras dentro de los factores X y Y disminuimos los riesgos de incendios; este método permite cuantificar los daños y su aplicación frecuente minimiza los daños a personas.")
    pdf.ln(5)
    
    pdf.set_font("Arial", "I", 8)
    pdf.multi_cell(0, 4, "AVISO DE DERECHOS DE AUTOR: Este software ha sido desarrollado siguiendo las directrices metodológicas del Método MESERI bajo la estructura del autor. Queda prohibida la reproducción parcial o total de esta herramienta o su alteración lógica sin la debida autorización del titular de la propiedad intelectual.")
    return pdf.output()

st.markdown("<br>", unsafe_allow_html=True)
st.download_button(
    label="📥 DESCARGAR REPORTE TOTAL EN PDF",
    data=BytesIO(generar_reporte_pdf()),
    file_name=f"Reporte_Meseri_{razon_social.replace(' ', '_') if razon_social else 'Proyecto'}.pdf",
    mime="application/pdf"
)

st.markdown("<br><p style='font-size:12px; color:gray; font-weight:normal !important;'><b>OBSERVACIONES:</b> Cada vez que se hacen mejoras dentro de los factores X y Y disminuimos los riesgos de incendios; este método permite cuantificar los daños y su aplicación frecuente minimiza los daños a personas.</p>", unsafe_allow_html=True)
st.warning("⚠️ **AVISO DE DERECHOS DE AUTOR:** Este software ha sido desarrollado siguiendo las directrices metodológicas del Método MESERI bajo la estructura del autor. Queda prohibida la reproducción parcial o total de esta herramienta o su alteración lógica sin la debida autorización del titular de la propiedad intelectual.")
