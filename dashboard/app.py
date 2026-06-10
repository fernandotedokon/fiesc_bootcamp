import streamlit as st
import pandas as pd

from database import load_detections
from metrics import calculate_metrics
from components import explode_detections

st.set_page_config(
    page_title="Crack AI Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title(
    "📊 Crack Detection Dashboard"
)

st.subheader(
    "Monitoramento das inspeções realizadas pelo sistema de detecção automática de trincas e fissuras."
)


df = load_detections()

metrics = calculate_metrics(df)

# KPIs

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Imagens Processadas",
        metrics["total_images"]
    )

with col2:
    st.metric(
        "Trincas Detectadas",
        metrics["total_cracks"]
    )

with col3:
    st.metric(
        "Média por Imagem",
        metrics["avg_cracks"]
    )

with col4:
    st.metric(
        "Confiança Média",
        f"{metrics['avg_confidence']:.2%}"
    )

st.divider()

# Evolução

st.subheader(
    "📈 Evolução das Inspeções"
)

if not df.empty:

    chart_df = (
        df.groupby("created_at")
        ["total_detections"]
        .sum()
        .reset_index()
    )

    chart_df = chart_df.set_index(
        "created_at"
    )

    st.line_chart(chart_df)

# Distribuição

st.divider()

st.subheader(
    "📊 Trincas por Inspeção"
)

if not df.empty:

    dist_df = (
        df[[
            "id",
            "total_detections"
        ]]
        .set_index("id")
    )

    st.bar_chart(dist_df)

# Confiança

st.divider()

st.subheader(
    "🎯 Distribuição de Confiança"
)

detail_df = explode_detections(df)

if not detail_df.empty:

    st.dataframe(
        detail_df,
        use_container_width=True
    )

# Histórico

st.divider()

st.subheader(
    "📋 Histórico de Inspeções"
)

st.dataframe(
    df,
    use_container_width=True
)

# Imagens

st.divider()

st.subheader(
    "🖼️ Últimas Imagens Processadas"
)

for _, row in df.head(5).iterrows():

    try:

        st.image(
            row["image_path"],
            caption=row["id"],
            width=400
        )

    except Exception:
        pass