import streamlit as st
import pandas as pd
import altair as alt
import kagglehub

# ===============================
# 1) Carregar e preparar o dataset
# ===============================
@st.cache_data
def load_data():
    path = kagglehub.dataset_download("adrianjuliusaluoch/daily-google-search-trends-us")
    df = pd.read_csv(f"{path}/trending_searches_in_us.csv", sep=",", header=0)

    df = df.dropna().drop_duplicates()

    for col in df.columns:
        if "date" in col.lower():
            df[col] = pd.to_datetime(df[col], errors="coerce")

    df["categories"] = df["categories"].astype(str).str.title()

    if "start_date" in df.columns:
        df["year"] = df["start_date"].dt.year

    return df

df = load_data()

# =====================
# Layout do Dashboard
# =====================
st.set_page_config(layout="wide")
st.title("📈 Dashboard — Tendências de Busca nos EUA (Google Trends)")

st.markdown("### Explore tendências, categorias e evolução temporal de buscas do Google nos EUA")

# =====================================================
# Filtro por categoria
# =====================================================
all_categories = sorted(df["categories"].unique())
selected_category = st.multiselect("Filtrar por categoria:", all_categories, default=all_categories)

df = df[df["categories"].isin(selected_category)]

# =====================================================
# Filtro por palavra-chave
# =====================================================
text_filter = st.text_input("Filtrar termos por texto:")

if text_filter.strip() != "":
    df = df[df["query"].str.contains(text_filter, case=False, na=False)]

# =====================================================
# Download do dataset filtrado
# =====================================================
@st.cache_data
def convert_csv(df):
    return df.to_csv(index=False).encode('utf-8')

st.download_button(
    "📥 Download do dataset filtrado",
    data=convert_csv(df),
    file_name="filtered_trends.csv",
    mime="text/csv"
)

# =====================================================
# GRÁFICO 1 — barras por ano
# =====================================================
st.header("1️⃣ Tópicos mais pesquisados por ano")

selected_year = st.selectbox("Selecione o ano:", sorted(df["year"].dropna().unique()))

df_year = df[df["year"] == selected_year]
df_top10 = df_year.sort_values(by="search_volume", ascending=False).head(10)

chart1 = alt.Chart(df_top10).mark_bar().encode(
    x=alt.X("query:N", sort="-y", title="Termo de Busca"),
    y=alt.Y("search_volume:Q", title="Volume de Buscas"),
    color="categories:N",
    tooltip=["query", "search_volume", "categories"]
).properties(
    width=800,
    height=400,
    title=f"Top 10 buscas em {selected_year}"
)

st.altair_chart(chart1, use_container_width=True)

# =====================================================
# GRÁFICO 2 — pizza de categorias
# =====================================================
st.header("2️⃣ Distribuição percentual por categoria")

cat_counts = df["categories"].value_counts().reset_index()
cat_counts.columns = ["categories", "count"]

chart2 = alt.Chart(cat_counts).mark_arc().encode(
    theta=alt.Theta(field="count", type="quantitative"),
    color=alt.Color(field="categories", type="nominal"),
    tooltip=["categories", "count"]
).properties(
    width=500,
    height=500,
    title="Participação das categorias nas buscas"
)

st.altair_chart(chart2, use_container_width=True)

# =====================================================
# NOVO GRÁFICO 3 — ÁREA ACUMULADA POR CATEGORIA
# =====================================================
st.header("3️⃣ Evolução das categorias ao longo do tempo")

df_area = df.groupby(["start_date", "categories"])["search_volume"].sum().reset_index()

chart3 = alt.Chart(df_area).mark_area(opacity=0.7).encode(
    x=alt.X("start_date:T", title="Tempo"),
    y=alt.Y("search_volume:Q", stack="zero", title="Volume de Busca (acumulado)"),
    color=alt.Color("categories:N", title="Categoria"),
    tooltip=["start_date", "categories", "search_volume"]
).properties(
    width=900,
    height=450,
    title="Participação das categorias ao longo do tempo"
)

st.altair_chart(chart3, use_container_width=True)


# =====================================================
# Detectar picos de busca (spikes)
# =====================================================
st.subheader("🚨 Detectando picos de busca")

df_spikes = df[df["increase_percentage"] > 300].sort_values(by="increase_percentage", ascending=False)
st.write("Critério: crescimento > 300% em relação ao histórico.")

st.dataframe(df_spikes[["query", "start_date", "increase_percentage", "categories"]])

if df_spikes.empty:
    st.info("Nenhum pico detectado neste filtro.")
else:
    st.success(f"Foram detectados {len(df_spikes)} picos de busca.")

# =====================================================
# Tabela final
# =====================================================
st.header("📊 Dados utilizados no dashboard")
st.dataframe(df)

