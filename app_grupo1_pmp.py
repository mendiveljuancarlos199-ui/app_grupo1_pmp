import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# =====================================
# CONFIGURACIÓN
# =====================================

st.set_page_config(
    page_title="Sistema PMP - Ebanistería ANTO",
    page_icon="🏭",
    layout="wide"
)

# =====================================
# ENCABEZADO
# =====================================

st.title("🏭 EBANISTERÍA ANTO")

st.markdown("""
## Sistema Inteligente del Programa Maestro de Producción

**Carrera:** Ingeniería Industrial

**Curso:** Gestión de la Cadena de Suministro

**Herramienta:** Python + Streamlit

---

Este sistema integra las etapas del Programa Maestro de Producción permitiendo
planificar, controlar y monitorear la producción mediante indicadores y gráficos
gerenciales.
""")

st.divider()

# =====================================
# MENÚ LATERAL
# =====================================

menu = st.sidebar.selectbox(

    "📂 Seleccione una opción",

    [

        "🏠 Inicio",

        "📈 Pronóstico",

        "📦 Plan Agregado",

        "🏭 Programa Maestro (PMP)",

        "⚙ Implementación",

        "📊 Seguimiento",

        "📈 Dashboard Gerencial"

    ]

)

st.sidebar.success("Sistema PMP")

st.sidebar.info("""

Empresa

EBANISTERÍA ANTO

------------------------

Proyecto desarrollado en

Python + Streamlit

------------------------

Ingeniería Industrial

UPN

""")

# =====================================
# PÁGINA PRINCIPAL
# =====================================

if menu=="🏠 Inicio":

    st.success("Bienvenido al Sistema Inteligente del Programa Maestro de Producción")

    c1,c2,c3,c4=st.columns(4)

    c1.metric(

        "Cumplimiento",

        "95.12 %",

        "+20.59 %"

    )

    c2.metric(

        "Producción",

        "631",

        "Unidades"

    )

    c3.metric(

        "Operarios",

        "5"

    )

    c4.metric(

        "Plan Agregado",

        "PERSECUCIÓN"

    )

    st.divider()

    col1,col2=st.columns(2)

    with col1:

        st.subheader("Objetivo")

        st.write("""

El sistema permite integrar el pronóstico,

el plan agregado, el programa maestro,

el seguimiento y los indicadores para

apoyar la toma de decisiones.

""")

    with col2:

        st.subheader("Resultados")

        st.success("✔ Demanda cubierta")

        st.success("✔ Capacidad suficiente")

        st.success("✔ Indicadores controlados")

        st.success("✔ Producción planificada")

    st.progress(95)

    st.info("Nivel de cumplimiento general : 95.12 %")
    # =====================================
# PRONÓSTICO
# =====================================

if menu=="📈 Pronóstico":

    st.header("📈 Pronóstico de la Demanda")

    c1,c2,c3=st.columns(3)

    with c1:
        ropero=st.number_input(
            "Roperos",
            min_value=0,
            value=37
        )

    with c2:
        cama=st.number_input(
            "Camas",
            min_value=0,
            value=34
        )

    with c3:
        escritorio=st.number_input(
            "Escritorios",
            min_value=0,
            value=31
        )

    total=ropero+cama+escritorio

    st.metric(
        "Demanda Total",
        f"{total} unidades"
    )

    meses=["Mayo","Junio","Julio","Agosto","Setiembre","Octubre"]
    demanda=[102,98,110,103,113,105]

    fig,ax=plt.subplots(figsize=(8,4))

    ax.plot(
        meses,
        demanda,
        marker="o",
        linewidth=3
    )

    ax.set_title("Pronóstico de la Demanda")
    ax.set_ylabel("Unidades")

    st.pyplot(fig)

    if total<=110:
        st.success("La demanda puede ser atendida con la capacidad actual.")
    else:
        st.warning("Se recomienda incrementar la capacidad.")

# =====================================
# PLAN AGREGADO
# =====================================

if menu=="📦 Plan Agregado":

    st.header("📦 Plan Agregado de Producción")

    datos=pd.DataFrame({

        "Plan":[
            "Persecución",
            "Nivelación",
            "Mixto"
        ],

        "Costo (S/)":[
            66475,
            70425,
            67299
        ]

    })

    st.dataframe(
        datos,
        use_container_width=True
    )

    st.success(
        "✅ Plan seleccionado: PERSECUCIÓN"
    )

    st.write("""
Se seleccionó el plan de persecución debido a que
presenta el menor costo total para el horizonte de
planeación y permite responder directamente a la
variación de la demanda.
""")

    fig,ax=plt.subplots(figsize=(8,4))

    ax.bar(
        datos["Plan"],
        datos["Costo (S/)"]
    )

    ax.set_title("Comparación de Costos")

    st.pyplot(fig)

# =====================================
# PMP
# =====================================

if menu=="🏭 Programa Maestro (PMP)":

    st.header("🏭 Programa Maestro de Producción")

    tabla=pd.DataFrame({

        "Producto":[
            "Ropero",
            "Cama",
            "Escritorio"
        ],

        "Mayo":[37,34,31],
        "Junio":[37,31,30],
        "Julio":[41,37,32],
        "Agosto":[38,34,31],
        "Setiembre":[42,38,33],
        "Octubre":[41,34,31],
        "Total":[236,208,187]

    })

    st.dataframe(
        tabla,
        use_container_width=True
    )

    c1,c2,c3=st.columns(3)

    c1.metric(
        "Horas Hombre",
        "3723"
    )

    c2.metric(
        "Capacidad",
        "4032"
    )

    c3.metric(
        "Balance",
        "309"
    )

    st.success("Existe capacidad suficiente para cumplir el PMP.")

# =====================================
# IMPLEMENTACIÓN
# =====================================

if menu=="⚙ Implementación":

    st.header("⚙ Implementación")

    implementacion=pd.DataFrame({

        "Actividad":[
            "Capacitación",
            "Planificación",
            "Producción",
            "Control",
            "Evaluación"
        ],

        "Responsable":[
            "Jefe Producción",
            "Planeamiento",
            "Operarios",
            "Supervisor",
            "Gerencia"
        ],

        "Estado":[
            "✔",
            "✔",
            "✔",
            "✔",
            "✔"
        ]

    })

    st.dataframe(
        implementacion,
        use_container_width=True
    )

    st.success("Todas las actividades fueron implementadas correctamente.")
    # =====================================
# SEGUIMIENTO
# =====================================

if menu=="📊 Seguimiento":

    st.header("📊 Seguimiento del Cumplimiento")

    seguimiento=pd.DataFrame({

        "Mes":[
            "Mayo","Junio","Julio",
            "Agosto","Setiembre","Octubre"
        ],

        "Programados":[102,98,110,103,113,105],

        "Cumplidos":[97,93,105,98,108,100],

        "No Cumplidos":[5,5,5,5,5,5],

        "Cumplimiento (%)":[
            95.10,
            94.90,
            95.45,
            95.15,
            95.57,
            95.24
        ]

    })

    st.dataframe(seguimiento,use_container_width=True)

    c1,c2,c3=st.columns(3)

    c1.metric("Cumplimiento","95.12 %")
    c2.metric("Meta","95 %")
    c3.metric("Estado","✔ Cumplido")

    fig,ax=plt.subplots(figsize=(9,4))

    ax.plot(
        seguimiento["Mes"],
        seguimiento["Cumplimiento (%)"],
        marker="o",
        linewidth=3,
        label="Cumplimiento"
    )

    ax.axhline(
        y=95,
        color="red",
        linestyle="--",
        label="Meta"
    )

    ax.legend()

    st.pyplot(fig)

# =====================================
# DASHBOARD GERENCIAL
# =====================================

if menu=="📈 Dashboard Gerencial":

    st.header("📈 Dashboard Gerencial")

    k1,k2,k3,k4=st.columns(4)

    k1.metric("Cumplimiento","95.12 %","+20.59 %")
    k2.metric("Producción","631")
    k3.metric("Operarios","5")
    k4.metric("Plan","Persecución")

    st.divider()

    col1,col2=st.columns(2)

    # -------------------------
    # Gráfico 1
    # -------------------------

    with col1:

        meses=["May","Jun","Jul","Ago","Sep","Oct"]

        demanda=[102,98,110,103,113,105]

        fig,ax=plt.subplots(figsize=(6,4))

        ax.plot(
            meses,
            demanda,
            marker="o",
            linewidth=3
        )

        ax.set_title("Pronóstico de Demanda")

        st.pyplot(fig)

    # -------------------------
    # Gráfico 2
    # -------------------------

    with col2:

        planes=["Persecución","Nivelación","Mixto"]

        costos=[66475,70425,67299]

        fig,ax=plt.subplots(figsize=(6,4))

        ax.bar(
            planes,
            costos
        )

        ax.set_title("Costo del Plan Agregado")

        st.pyplot(fig)

    st.divider()

    col3,col4=st.columns(2)

    # -------------------------
    # Gráfico 3
    # -------------------------

    with col3:

        asis=[79.17,63.48,85.60,66.23,56.03,77.05]

        tobe=[95.15,95.05,95.15,95.19,95.05,95.15]

        fig,ax=plt.subplots(figsize=(6,4))

        ax.plot(
            meses,
            asis,
            marker="o",
            linewidth=3,
            label="AS IS"
        )

        ax.plot(
            meses,
            tobe,
            marker="o",
            linewidth=3,
            label="TO BE"
        )

        ax.legend()

        ax.set_title("Cumplimiento")

        st.pyplot(fig)

    # -------------------------
    # Gráfico 4
    # -------------------------

    with col4:

        datos=[3723,4032]

        nombres=[
            "Horas Requeridas",
            "Horas Disponibles"
        ]

        fig,ax=plt.subplots(figsize=(6,4))

        ax.pie(
            datos,
            labels=nombres,
            autopct="%1.1f%%",
            startangle=90
        )

        ax.set_title("Capacidad")

        st.pyplot(fig)

    st.divider()

    st.subheader("📋 Indicadores Gerenciales")

    c1,c2,c3,c4=st.columns(4)

    c1.success("✔ Meta alcanzada")

    c2.info("📦 Producción estable")

    c3.warning("⚠ Inventario controlado")

    c4.success("📈 Capacidad suficiente")

    st.progress(95)

    st.success("""
El Programa Maestro de Producción permitió satisfacer la demanda proyectada mediante el Plan Agregado de Persecución,
obteniendo un cumplimiento promedio del 95.12 %, manteniendo capacidad suficiente y garantizando la continuidad de la producción.
""")

st.divider()

st.caption(
"Proyecto desarrollado en Python + Streamlit | Ingeniería Industrial | UPN"
)
# =====================================
# AS IS - TO BE - ESTANDARIZACIÓN
# =====================================

st.divider()

st.header("📌 Análisis de Mejora del Proceso")

col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("🔴 AS IS")
    st.error("""
• Cumplimiento promedio: 79.17 %

• Procesos manuales.

• No existía planificación formal.

• Retrasos en la producción.

• Alto riesgo de incumplimiento.
""")

with col2:
    st.subheader("🟢 TO BE")
    st.success("""
• Cumplimiento promedio: 95.12 %

• Programa Maestro implementado.

• Producción planificada.

• Mejor utilización de recursos.

• Control mediante indicadores.
""")

with col3:
    st.subheader("⭐ ESTANDARIZACIÓN")
    st.info("""
• Procedimientos documentados.

• Indicadores KPI definidos.

• Seguimiento mensual.

• Mejora continua.

• Control permanente del PMP.
""")