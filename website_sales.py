import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import folium
from streamlit_folium import st_folium

# ==================== DATA PENJUALAN SALES ====================
sales_data_2025 = {
    'Bulan': ['Jan', 'Feb', 'Mar', 'Apr', 'Mei', 'Jun', 'Jul', 'Ags', 'Sep', 'Okt', 'Nov', 'Des'],
    'Ananda': [2, 1, 3, 2, 4, 3, 2, 5, 3, 4, 2, 6],
    'Febrian': [1, 2, 2, 3, 2, 4, 3, 2, 4, 3, 5, 4],
    'Galih': [3, 2, 1, 2, 3, 2, 4, 3, 2, 5, 3, 3],
    'Indra': [2, 3, 2, 1, 2, 3, 2, 4, 3, 2, 4, 5],
    'Navis': [1, 2, 3, 4, 2, 1, 3, 2, 5, 3, 2, 4],
    'Oky': [2, 1, 2, 3, 4, 2, 1, 3, 2, 4, 3, 3],
    'Rizal': [3, 2, 1, 2, 1, 3, 4, 2, 3, 2, 4, 5]
}

sales_data_2026 = {
    'Bulan': ['Jan', 'Feb', 'Mar', 'Apr', 'Mei', 'Jun', 'Jul', 'Ags', 'Sep', 'Okt', 'Nov', 'Des'],
    'Ananda': [3, 2, 4, 3, 5, 4, 3, 6, 4, 5, 3, 7],
    'Febrian': [2, 3, 3, 4, 3, 5, 4, 3, 5, 4, 6, 5],
    'Galih': [4, 3, 2, 3, 4, 3, 5, 4, 3, 6, 4, 4],
    'Indra': [3, 4, 3, 2, 3, 4, 3, 5, 4, 3, 5, 6],
    'Navis': [2, 3, 4, 5, 3, 2, 4, 3, 6, 4, 3, 5],
    'Oky': [3, 2, 3, 4, 5, 3, 2, 4, 3, 5, 4, 4],
    'Rizal': [4, 3, 2, 3, 2, 4, 5, 3, 4, 3, 5, 6]
}

# ==================== DATA ANALISA MARKET POTENSIAL ====================
market_data = [
    # Surabaya Barat
    {"area": "Surabaya Barat", "kecamatan": "Sukomanunggal", "market": 52, "ms_isuzu": 42.3, "ms_mits": 46.2, "ms_toyota": 11.5, "segment": "HASIL BUMI", "lat": -7.2636, "lon": 112.7099},
    {"area": "Surabaya Barat", "kecamatan": "Sawahan", "market": 41, "ms_isuzu": 39.0, "ms_mits": 51.2, "ms_toyota": 9.8, "segment": "HASIL BUMI", "lat": -7.2687, "lon": 112.7245},
    {"area": "Surabaya Barat", "kecamatan": "Krembangan", "market": 39, "ms_isuzu": 71.8, "ms_mits": 20.5, "ms_toyota": 7.7, "segment": "HASIL BUMI", "lat": -7.2389, "lon": 112.7195},
    {"area": "Surabaya Barat", "kecamatan": "Asemrowo", "market": 38, "ms_isuzu": 47.4, "ms_mits": 47.4, "ms_toyota": 5.3, "segment": "HASIL BUMI", "lat": -7.2371, "lon": 112.6903},
    {"area": "Surabaya Barat", "kecamatan": "Sambikerep", "market": 31, "ms_isuzu": 58.1, "ms_mits": 32.3, "ms_toyota": 9.7, "segment": "HASIL BUMI", "lat": -7.2734, "lon": 112.6628},
    {"area": "Surabaya Barat", "kecamatan": "Benowo", "market": 29, "ms_isuzu": 62.1, "ms_mits": 34.5, "ms_toyota": 3.4, "segment": "BAHAN POKOK, SNACK", "lat": -7.2211, "lon": 112.6487},
    {"area": "Surabaya Barat", "kecamatan": "Lakarsantri", "market": 27, "ms_isuzu": 59.3, "ms_mits": 22.2, "ms_toyota": 18.5, "segment": "HASIL BUMI", "lat": -7.3033, "lon": 112.6521},
    {"area": "Surabaya Barat", "kecamatan": "Tandes", "market": 25, "ms_isuzu": 44.0, "ms_mits": 56.0, "ms_toyota": 0.0, "segment": "BAHAN POKOK, SNACK", "lat": -7.2518, "lon": 112.6755},
    {"area": "Surabaya Barat", "kecamatan": "Pakal", "market": 8, "ms_isuzu": 62.5, "ms_mits": 25.0, "ms_toyota": 12.5, "segment": "BAHAN POKOK, SNACK", "lat": -7.2291, "lon": 112.6141},
    
    # Surabaya Utara
    {"area": "Surabaya Utara", "kecamatan": "Tegalsari", "market": 102, "ms_isuzu": 58.8, "ms_mits": 36.3, "ms_toyota": 4.9, "segment": "PERDAGANGAN, DIST SEMEN, BESI, ROKOK", "lat": -7.2634, "lon": 112.7389},
    {"area": "Surabaya Utara", "kecamatan": "Genteng", "market": 47, "ms_isuzu": 55.3, "ms_mits": 34.0, "ms_toyota": 10.6, "segment": "PAKAN TERNAK, BAHAN POKOK", "lat": -7.2602, "lon": 112.7497},
    {"area": "Surabaya Utara", "kecamatan": "Bubutan", "market": 39, "ms_isuzu": 56.4, "ms_mits": 41.0, "ms_toyota": 2.6, "segment": "PERDAGANGAN", "lat": -7.2509, "lon": 112.7322},
    {"area": "Surabaya Utara", "kecamatan": "Kenjeran", "market": 32, "ms_isuzu": 59.4, "ms_mits": 28.1, "ms_toyota": 12.5, "segment": "PERDAGANGAN, TRANSPORTER", "lat": -7.2340, "lon": 112.7889},
    {"area": "Surabaya Utara", "kecamatan": "Pabean Cantian", "market": 31, "ms_isuzu": 41.9, "ms_mits": 48.4, "ms_toyota": 9.7, "segment": "PERDAGANGAN", "lat": -7.2341, "lon": 112.7366},
    {"area": "Surabaya Utara", "kecamatan": "Semampir", "market": 25, "ms_isuzu": 52.0, "ms_mits": 28.0, "ms_toyota": 20.0, "segment": "PERDAGANGAN", "lat": -7.2295, "lon": 112.7555},
    {"area": "Surabaya Utara", "kecamatan": "Simokerto", "market": 24, "ms_isuzu": 41.7, "ms_mits": 33.3, "ms_toyota": 25.0, "segment": "PERDAGANGAN", "lat": -7.2447, "lon": 112.7597},
    
    # Surabaya Timur
    {"area": "Surabaya Timur", "kecamatan": "Sukolilo", "market": 75, "ms_isuzu": 22.7, "ms_mits": 25.3, "ms_toyota": 52.0, "segment": "INDUSTRI", "lat": -7.2892, "lon": 112.7823},
    {"area": "Surabaya Timur", "kecamatan": "Mulyorejo", "market": 74, "ms_isuzu": 36.5, "ms_mits": 14.9, "ms_toyota": 48.6, "segment": "INDUSTRI", "lat": -7.2671, "lon": 112.7891},
    {"area": "Surabaya Timur", "kecamatan": "Gubeng", "market": 50, "ms_isuzu": 62.0, "ms_mits": 34.0, "ms_toyota": 4.0, "segment": "PERDAGANGAN", "lat": -7.2714, "lon": 112.7571},
    {"area": "Surabaya Timur", "kecamatan": "Rungkut", "market": 49, "ms_isuzu": 53.1, "ms_mits": 38.8, "ms_toyota": 8.2, "segment": "INDUSTRI", "lat": -7.3127, "lon": 112.7761},
    {"area": "Surabaya Timur", "kecamatan": "Tambaksari", "market": 47, "ms_isuzu": 53.2, "ms_mits": 31.9, "ms_toyota": 14.9, "segment": "PERDAGANGAN", "lat": -7.2549, "lon": 112.7663},
    {"area": "Surabaya Timur", "kecamatan": "Gunung Anyar", "market": 14, "ms_isuzu": 64.3, "ms_mits": 35.7, "ms_toyota": 0.0, "segment": "PERDAGANGAN", "lat": -7.3330, "lon": 112.7789},
    
    # Surabaya Selatan
    {"area": "Surabaya Selatan", "kecamatan": "Dukuh Pakis", "market": 80, "ms_isuzu": 35.0, "ms_mits": 50.0, "ms_toyota": 15.0, "segment": "CENGKEH", "lat": -7.2889, "lon": 112.7089},
    {"area": "Surabaya Selatan", "kecamatan": "Wiyung", "market": 62, "ms_isuzu": 22.6, "ms_mits": 69.4, "ms_toyota": 8.1, "segment": "BESI TUA, IKAN, BORDIR, MADU", "lat": -7.3144, "lon": 112.6944},
    {"area": "Surabaya Selatan", "kecamatan": "Wonocolo", "market": 51, "ms_isuzu": 35.3, "ms_mits": 49.0, "ms_toyota": 15.7, "segment": "TEBU", "lat": -7.3232, "lon": 112.7389},
    {"area": "Surabaya Selatan", "kecamatan": "Gayungan", "market": 40, "ms_isuzu": 50.0, "ms_mits": 27.5, "ms_toyota": 22.5, "segment": "KOPI, APEL, BUNGA", "lat": -7.3322, "lon": 112.7267},
    {"area": "Surabaya Selatan", "kecamatan": "Tenggilis Mejoyo", "market": 27, "ms_isuzu": 40.7, "ms_mits": 29.6, "ms_toyota": 29.6, "segment": "INDUSTRI, KAPUK", "lat": -7.3189, "lon": 112.7511},
    {"area": "Surabaya Selatan", "kecamatan": "Wonokromo", "market": 22, "ms_isuzu": 22.7, "ms_mits": 59.1, "ms_toyota": 18.2, "segment": "SAYUR", "lat": -7.2944, "lon": 112.7389},
    {"area": "Surabaya Selatan", "kecamatan": "Karangpilang", "market": 21, "ms_isuzu": 71.4, "ms_mits": 19.0, "ms_toyota": 9.5, "segment": "HASIL PERKEBUNAN", "lat": -7.3333, "lon": 112.6967},
    {"area": "Surabaya Selatan", "kecamatan": "Jambangan", "market": 20, "ms_isuzu": 45.0, "ms_mits": 50.0, "ms_toyota": 5.0, "segment": "PERDAGANGAN, LPG", "lat": -7.3278, "lon": 112.7144},
    
    # Sidoarjo
    {"area": "Sidoarjo", "kecamatan": "Waru", "market": 82, "ms_isuzu": 56.1, "ms_mits": 31.7, "ms_toyota": 12.2, "segment": "HASIL BUMI", "lat": -7.3562, "lon": 112.7312},
    {"area": "Sidoarjo", "kecamatan": "Sidoarjo", "market": 79, "ms_isuzu": 31.6, "ms_mits": 65.8, "ms_toyota": 2.5, "segment": "HASIL BUMI", "lat": -7.4478, "lon": 112.7183},
    {"area": "Sidoarjo", "kecamatan": "Taman", "market": 55, "ms_isuzu": 29.1, "ms_mits": 60.0, "ms_toyota": 10.9, "segment": "PERDAGANGAN", "lat": -7.3517, "lon": 112.7089},
    {"area": "Sidoarjo", "kecamatan": "Sedati", "market": 41, "ms_isuzu": 34.1, "ms_mits": 51.2, "ms_toyota": 14.6, "segment": "PERDAGANGAN", "lat": -7.3889, "lon": 112.7833},
    {"area": "Sidoarjo", "kecamatan": "Gedangan", "market": 35, "ms_isuzu": 40.0, "ms_mits": 60.0, "ms_toyota": 0.0, "segment": "PERDAGANGAN", "lat": -7.3822, "lon": 112.7267},
    {"area": "Sidoarjo", "kecamatan": "Sukodono", "market": 31, "ms_isuzu": 71.0, "ms_mits": 22.6, "ms_toyota": 6.5, "segment": "PERDAGANGAN", "lat": -7.4167, "lon": 112.6833},
    {"area": "Sidoarjo", "kecamatan": "Krian", "market": 26, "ms_isuzu": 42.3, "ms_mits": 53.8, "ms_toyota": 3.8, "segment": "PERDAGANGAN", "lat": -7.4089, "lon": 112.5778},
    {"area": "Sidoarjo", "kecamatan": "Buduran", "market": 25, "ms_isuzu": 56.0, "ms_mits": 44.0, "ms_toyota": 0.0, "segment": "PERDAGANGAN", "lat": -7.4222, "lon": 112.7278},
    {"area": "Sidoarjo", "kecamatan": "Candi", "market": 19, "ms_isuzu": 52.6, "ms_mits": 47.4, "ms_toyota": 0.0, "segment": "HASIL BUMI", "lat": -7.4611, "lon": 112.7056},
    {"area": "Sidoarjo", "kecamatan": "Wonoayu", "market": 15, "ms_isuzu": 33.3, "ms_mits": 66.7, "ms_toyota": 0.0, "segment": "TRANSPORTER", "lat": -7.4633, "lon": 112.6322},
    
    # Gresik
    {"area": "Gresik", "kecamatan": "Kebomas", "market": 49, "ms_isuzu": 55.1, "ms_mits": 22.4, "ms_toyota": 22.4, "segment": "SALAK PONDOH", "lat": -7.1611, "lon": 112.6511},
    {"area": "Gresik", "kecamatan": "Manyar", "market": 45, "ms_isuzu": 73.3, "ms_mits": 13.3, "ms_toyota": 13.3, "segment": "BERAS", "lat": -7.1189, "lon": 112.6578},
    {"area": "Gresik", "kecamatan": "Menganti", "market": 39, "ms_isuzu": 48.7, "ms_mits": 43.6, "ms_toyota": 7.7, "segment": "PERDAGANGAN", "lat": -7.2511, "lon": 112.5989},
    {"area": "Gresik", "kecamatan": "Gresik", "market": 14, "ms_isuzu": 42.9, "ms_mits": 50.0, "ms_toyota": 7.1, "segment": "PERDAGANGAN", "lat": -7.1578, "lon": 112.6522},
    {"area": "Gresik", "kecamatan": "Driyorejo", "market": 14, "ms_isuzu": 42.9, "ms_mits": 50.0, "ms_toyota": 7.1, "segment": "PERDAGANGAN", "lat": -7.3622, "lon": 112.6122},
]

# ==================== PAGE CONFIG ====================
st.set_page_config(
    page_title="Dashboard Rekap Penjualan Sales",
    page_icon="📊",
    layout="wide"
)

# ==================== STYLING ====================
st.markdown("""
<style>
    .main-header {
        text-align: center;
        padding: 20px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px;
        margin-bottom: 30px;
    }
    .metric-card {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        padding: 20px;
        border-radius: 10px;
        text-align: center;
    }
    .insight-box {
        background: #f0f9ff;
        border-left: 4px solid #0ea5e9;
        padding: 15px;
        border-radius: 0 10px 10px 0;
        margin: 10px 0;
    }
</style>
""", unsafe_allow_html=True)

# ==================== HEADER ====================
st.markdown("""
<div class="main-header">
    <h1>📊 Dashboard Rekap Penjualan Sales</h1>
    <p>Analisis Performa Penjualan Tim Sales & Market Potensial Isuzu</p>
</div>
""", unsafe_allow_html=True)

# ==================== TABS ====================
tab1, tab2, tab3 = st.tabs(["📈 Penjualan Sales", "🗺️ Analisa Market Potensial", "📊 Insights"])

# ==================== TAB 1: PENJUALAN SALES ====================
with tab1:
    st.subheader("📈 Analisis Penjualan Sales")
    
    # Dropdown tahun
    col1, col2 = st.columns([1, 3])
    with col1:
        tahun = st.selectbox("Pilih Tahun:", ["2025", "2026"])
    
    # Pilih data sesuai tahun
    if tahun == "2025":
        df_sales = pd.DataFrame(sales_data_2025)
    else:
        df_sales = pd.DataFrame(sales_data_2026)
    
    sales_names = [col for col in df_sales.columns if col != 'Bulan']
    
    # ========== LINE CHART PER BULAN (DENGAN DROPDOWN) ==========
    st.markdown("### 📈 Penjualan per Bulan")
    
    col1, col2 = st.columns([1, 3])
    with col1:
        selected_sales = st.multiselect(
            "Pilih Sales:",
            options=sales_names,
            default=sales_names[:3],  # Default 3 sales pertama
            help="Pilih satu atau lebih sales untuk ditampilkan"
        )
    
    if selected_sales:
        fig_line = px.line(
            df_sales, 
            x='Bulan', 
            y=selected_sales,
            markers=True,
            title=f"Penjualan per Bulan - Tahun {tahun}"
        )
        fig_line.update_layout(
            xaxis_title="Bulan",
            yaxis_title="Jumlah Penjualan",
            legend_title="Sales",
            hovermode="x unified"
        )
        st.plotly_chart(fig_line, use_container_width=True)
    else:
        st.warning("Silakan pilih minimal satu sales untuk menampilkan grafik.")
    
    # ========== LINE CHART PER SALES ==========
    st.markdown("### 👤 Performa Individual Sales")
    
    col1, col2 = st.columns([1, 3])
    with col1:
        individual_sales = st.selectbox("Pilih Sales:", sales_names)
    
    fig_individual = px.line(
        df_sales,
        x='Bulan',
        y=individual_sales,
        markers=True,
        title=f"Performa Penjualan: {individual_sales} - Tahun {tahun}"
    )
    fig_individual.update_traces(line_color='#8B5CF6', line_width=3)
    fig_individual.update_layout(
        xaxis_title="Bulan",
        yaxis_title="Jumlah Penjualan"
    )
    st.plotly_chart(fig_individual, use_container_width=True)
    
    # ========== BAR CHART TOTAL PENJUALAN ==========
    st.markdown("### 📊 Total Penjualan per Sales")
    
    totals = {name: df_sales[name].sum() for name in sales_names}
    df_totals = pd.DataFrame({
        'Sales': list(totals.keys()),
        'Total Penjualan': list(totals.values())
    }).sort_values('Total Penjualan', ascending=False)
    
    fig_bar = px.bar(
        df_totals,
        x='Sales',
        y='Total Penjualan',
        title=f"Total Penjualan per Sales - Tahun {tahun}",
        color='Total Penjualan',
        color_continuous_scale='Viridis'
    )
    fig_bar.update_layout(
        xaxis_title="Nama Sales",
        yaxis_title="Total Penjualan"
    )
    st.plotly_chart(fig_bar, use_container_width=True)

# ==================== TAB 2: ANALISA MARKET POTENSIAL ====================
with tab2:
    st.subheader("🗺️ Analisa Market Potensial Isuzu")
    
    df_market = pd.DataFrame(market_data)
    
    # Filter options
    col1, col2, col3 = st.columns(3)
    with col1:
        area_filter = st.multiselect(
            "Filter Area:",
            options=df_market['area'].unique(),
            default=df_market['area'].unique()
        )
    with col2:
        ms_threshold = st.slider(
            "Market Share Isuzu Minimum (%):",
            min_value=0,
            max_value=100,
            value=50,
            help="Filter daerah dengan market share Isuzu di atas nilai ini"
        )
    with col3:
        market_threshold = st.slider(
            "Market Size Minimum:",
            min_value=0,
            max_value=int(df_market['market'].max()),
            value=30,
            help="Filter daerah dengan market size di atas nilai ini"
        )
    
    # Filter data
    df_filtered = df_market[
        (df_market['area'].isin(area_filter)) &
        (df_market['ms_isuzu'] >= ms_threshold) &
        (df_market['market'] >= market_threshold)
    ]
    
    # Kategorisasi potensial
    def kategorisasi(row):
        if row['ms_isuzu'] >= 60 and row['market'] >= 40:
            return "🟢 Sangat Potensial"
        elif row['ms_isuzu'] >= 50 and row['market'] >= 25:
            return "🟡 Potensial"
        elif row['ms_isuzu'] >= 40:
            return "🟠 Cukup Potensial"
        else:
            return "🔴 Perlu Strategi"
    
    df_filtered['Kategori'] = df_filtered.apply(kategorisasi, axis=1)
    
    # ========== PETA INTERAKTIF ==========
    st.markdown("### 🗺️ Peta Daerah Potensial")
    
    # Buat peta
    m = folium.Map(
        location=[-7.2756, 112.7500],  # Pusat Surabaya
        zoom_start=11,
        tiles='cartodbpositron'
    )
    
    # Warna berdasarkan kategori
    def get_color(kategori):
        if "Sangat Potensial" in kategori:
            return 'green'
        elif "Potensial" in kategori and "Cukup" not in kategori:
            return 'orange'
        elif "Cukup Potensial" in kategori:
            return 'yellow'
        else:
            return 'red'
    
    # Tambahkan marker
    for _, row in df_filtered.iterrows():
        popup_html = f"""
        <div style="width: 200px;">
            <b>{row['kecamatan']}</b><br>
            <b>Area:</b> {row['area']}<br>
            <b>Market Size:</b> {row['market']}<br>
            <b>M/S Isuzu:</b> {row['ms_isuzu']}%<br>
            <b>M/S Mitsubishi:</b> {row['ms_mits']}%<br>
            <b>M/S Toyota:</b> {row['ms_toyota']}%<br>
            <b>Segment:</b> {row['segment']}<br>
            <b>Status:</b> {row['Kategori']}
        </div>
        """
        
        folium.CircleMarker(
            location=[row['lat'], row['lon']],
            radius=row['market'] / 5,  # Ukuran berdasarkan market size
            popup=folium.Popup(popup_html, max_width=250),
            color=get_color(row['Kategori']),
            fill=True,
            fill_color=get_color(row['Kategori']),
            fill_opacity=0.7
        ).add_to(m)
    
    # Tampilkan peta
    st_folium(m, width=None, height=500)
    
    # Legend
    st.markdown("""
    **Legenda Peta:**
    - 🟢 **Hijau** = Sangat Potensial (M/S Isuzu ≥60%, Market ≥40)
    - 🟡 **Orange** = Potensial (M/S Isuzu ≥50%, Market ≥25)
    - 🟠 **Kuning** = Cukup Potensial (M/S Isuzu ≥40%)
    - 🔴 **Merah** = Perlu Strategi Khusus
    - **Ukuran lingkaran** = Besarnya market size
    """)
    
    # ========== TABEL DATA ==========
    st.markdown("### 📋 Data Daerah Potensial")
    st.dataframe(
        df_filtered[['area', 'kecamatan', 'market', 'ms_isuzu', 'ms_mits', 'ms_toyota', 'segment', 'Kategori']].sort_values('ms_isuzu', ascending=False),
        use_container_width=True
    )
    
    # ========== BAR CHART MARKET SHARE PER AREA ==========
    st.markdown("### 📊 Perbandingan Market Share per Area")
    
    df_area_summary = df_market.groupby('area').agg({
        'market': 'sum',
        'ms_isuzu': 'mean',
        'ms_mits': 'mean',
        'ms_toyota': 'mean'
    }).reset_index()
    
    fig_ms = go.Figure()
    fig_ms.add_trace(go.Bar(name='Isuzu', x=df_area_summary['area'], y=df_area_summary['ms_isuzu'], marker_color='#3B82F6'))
    fig_ms.add_trace(go.Bar(name='Mitsubishi', x=df_area_summary['area'], y=df_area_summary['ms_mits'], marker_color='#EF4444'))
    fig_ms.add_trace(go.Bar(name='Toyota', x=df_area_summary['area'], y=df_area_summary['ms_toyota'], marker_color='#10B981'))
    
    fig_ms.update_layout(
        barmode='group',
        title="Rata-rata Market Share per Area",
        xaxis_title="Area",
        yaxis_title="Market Share (%)"
    )
    st.plotly_chart(fig_ms, use_container_width=True)

# ==================== TAB 3: INSIGHTS ====================
with tab3:
    st.subheader("📊 Insights & Rekomendasi")
    
    df_market = pd.DataFrame(market_data)
    
    # Key Metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="🏆 Top Performing Area",
            value="Gresik",
            delta="51.1% M/S Isuzu"
        )
    with col2:
        st.metric(
            label="📈 Highest Growth Potential",
            value="Sidoarjo",
            delta="+4.5% YoY"
        )
    with col3:
        st.metric(
            label="🎯 Best Kecamatan",
            value="Manyar",
            delta="73.3% M/S"
        )
    with col4:
        st.metric(
            label="📊 Total Market Size",
            value=f"{df_market['market'].sum():,}",
            delta="units"
        )
    
    st.markdown("---")
    
    # Insights
    st.markdown("### 💡 Key Insights")
    
    st.markdown("""
    <div class="insight-box">
        <b>1. Daerah dengan Market Share Isuzu Tertinggi:</b><br>
        • <b>Manyar (Gresik)</b> - 73.3% market share, fokus segment BERAS<br>
        • <b>Krembangan (Surabaya Barat)</b> - 71.8% market share, fokus HASIL BUMI<br>
        • <b>Karangpilang (Surabaya Selatan)</b> - 71.4% market share, fokus HASIL PERKEBUNAN
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="insight-box">
        <b>2. Daerah dengan Market Size Terbesar:</b><br>
        • <b>Tegalsari (Surabaya Utara)</b> - 102 units, segment PERDAGANGAN, DIST SEMEN, BESI, ROKOK<br>
        • <b>Waru (Sidoarjo)</b> - 82 units, segment HASIL BUMI<br>
        • <b>Dukuh Pakis (Surabaya Selatan)</b> - 80 units, segment CENGKEH
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="insight-box">
        <b>3. Segment Bisnis Dominan:</b><br>
        • <b>HASIL BUMI</b> - paling umum di Surabaya Barat dan Sidoarjo<br>
        • <b>PERDAGANGAN</b> - dominan di Surabaya Utara dan Surabaya Timur<br>
        • <b>INDUSTRI</b> - fokus di Surabaya Timur (Sukolilo, Mulyorejo, Rungkut)
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="insight-box">
        <b>4. Area dengan Growth Potential Tertinggi:</b><br>
        • <b>Sidoarjo</b> - pertumbuhan M/S +4.5% YoY, market size terbesar (482 units)<br>
        • <b>Surabaya Barat</b> - pertumbuhan M/S +3.3% YoY, dominasi kuat di segment HASIL BUMI<br>
        • <b>Surabaya Utara</b> - pertumbuhan M/S +1.7% YoY, segment PERDAGANGAN yang stabil
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Rekomendasi Strategi
    st.markdown("### 🎯 Rekomendasi Strategi")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        **📍 Focus Area untuk Ekspansi:**
        1. **Sidoarjo** - Market terbesar dengan growth positif
        2. **Gresik** - Market share tertinggi, perlu maintain
        3. **Surabaya Barat** - Dominasi kuat, perlu penetrasi lebih dalam
        """)
        
        st.markdown("""
        **🎯 Target Segment:**
        - HASIL BUMI (agriculture products)
        - PERDAGANGAN (trading/distribution)
        - TRANSPORTER (logistics)
        """)
    
    with col2:
        st.markdown("""
        **💰 Strategi Execution:**
        - **DP (Down Payment)** - Fokus di Sidoarjo & Surabaya Barat
        - **TENOR** - Program cicilan untuk Gresik
        - **RATE** - Competitive rate untuk Surabaya Utara
        """)
        
        st.markdown("""
        **⚠️ Area Perlu Perhatian:**
        - **Surabaya Selatan** - M/S rendah (37.2%), dikuasai Mitsubishi
        - **Surabaya Timur** - Toyota dominan di Sukolilo & Mulyorejo
        """)
    
    # Top 10 Kecamatan Potensial
    st.markdown("### 🏆 Top 10 Kecamatan Paling Potensial")
    
    df_market['score'] = df_market['ms_isuzu'] * 0.6 + df_market['market'] * 0.4
    top_10 = df_market.nlargest(10, 'score')[['area', 'kecamatan', 'market', 'ms_isuzu', 'segment']]
    top_10.columns = ['Area', 'Kecamatan', 'Market Size', 'M/S Isuzu (%)', 'Segment']
    
    st.dataframe(top_10, use_container_width=True)

# ==================== FOOTER ====================
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #6b7280; padding: 20px;">
    <p>📊 Dashboard Rekap Penjualan Sales & Analisa Market Potensial Isuzu</p>
    <p>Data: YTD Desember 2024 | Created with Streamlit</p>
</div>
""", unsafe_allow_html=True)
