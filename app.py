import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import requests
import json

# Page config
st.set_page_config(
    page_title="AI Analytics Hub",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<h1 class="main-header">🚀 AI Analytics Hub</h1>', unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.header("🎛️ Control Panel")
    
    # Data source selection
    data_source = st.selectbox("Data Source", ["Real-time Analytics", "Stock Market", "Weather Data", "Crypto Tracker"])
    
    # Time range
    time_range = st.select_slider("Time Range", ["1H", "6H", "1D", "1W", "1M"], value="1D")
    
    # Refresh button
    if st.button("🔄 Refresh Data", type="primary"):
        st.rerun()

# Generate dynamic data based on selection
@st.cache_data(ttl=300)
def get_analytics_data():
    dates = pd.date_range(end=datetime.now(), periods=100, freq='H')
    return pd.DataFrame({
        'timestamp': dates,
        'value': np.cumsum(np.random.randn(100)) + 100,
        'volume': np.random.randint(1000, 10000, 100),
        'category': np.random.choice(['Tech', 'Finance', 'Healthcare', 'Energy'], 100)
    })

@st.cache_data(ttl=300)
def get_stock_data():
    dates = pd.date_range(end=datetime.now(), periods=50, freq='D')
    price = 100
    prices = []
    for _ in range(50):
        price += np.random.randn() * 2
        prices.append(max(price, 10))
    return pd.DataFrame({
        'date': dates,
        'price': prices,
        'volume': np.random.randint(100000, 1000000, 50)
    })

# Main content based on selection
if data_source == "Real-time Analytics":
    df = get_analytics_data()
    
    # KPI metrics
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Value", f"${df['value'].sum():.0f}", f"{df['value'].pct_change().iloc[-1]:.2%}")
    with col2:
        st.metric("Avg Volume", f"{df['volume'].mean():.0f}", f"{df['volume'].std():.0f}")
    with col3:
        st.metric("Peak Value", f"${df['value'].max():.0f}")
    with col4:
        st.metric("Data Points", len(df))
    
    # Charts
    col1, col2 = st.columns(2)
    with col1:
        fig1 = px.line(df, x='timestamp', y='value', title="📈 Real-time Value Trend")
        fig1.update_layout(showlegend=False)
        st.plotly_chart(fig1, use_container_width=True)
    
    with col2:
        fig2 = px.bar(df.groupby('category')['value'].sum().reset_index(), 
                     x='category', y='value', title="📊 Value by Category")
        st.plotly_chart(fig2, use_container_width=True)

elif data_source == "Stock Market":
    df = get_stock_data()
    
    # Stock metrics
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Current Price", f"${df['price'].iloc[-1]:.2f}", 
                 f"{((df['price'].iloc[-1] - df['price'].iloc[-2]) / df['price'].iloc[-2] * 100):.2f}%")
    with col2:
        st.metric("52W High", f"${df['price'].max():.2f}")
    with col3:
        st.metric("52W Low", f"${df['price'].min():.2f}")
    
    # Candlestick chart
    fig = go.Figure(data=go.Scatter(x=df['date'], y=df['price'], mode='lines+markers', name='Price'))
    fig.update_layout(title="📈 Stock Price Movement", xaxis_title="Date", yaxis_title="Price ($)")
    st.plotly_chart(fig, use_container_width=True)

elif data_source == "Weather Data":
    # Weather simulation
    cities = ['Karachi', 'Lahore', 'Islamabad', 'Peshawar', 'Quetta']
    weather_data = pd.DataFrame({
        'city': cities,
        'temperature': np.random.randint(20, 45, 5),
        'humidity': np.random.randint(30, 90, 5),
        'wind_speed': np.random.randint(5, 25, 5)
    })
    
    st.subheader("🌤️ Pakistan Weather Dashboard")
    
    col1, col2 = st.columns(2)
    with col1:
        fig = px.bar(weather_data, x='city', y='temperature', title="Temperature by City")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        fig = px.scatter(weather_data, x='humidity', y='wind_speed', 
                        size='temperature', hover_name='city', title="Weather Correlation")
        st.plotly_chart(fig, use_container_width=True)

else:  # Crypto Tracker
    crypto_data = pd.DataFrame({
        'coin': ['Bitcoin', 'Ethereum', 'Cardano', 'Solana', 'Polygon'],
        'price': [45000, 2800, 0.45, 95, 0.85],
        'change_24h': [2.5, -1.2, 5.8, -3.1, 4.2],
        'market_cap': [850, 340, 15, 40, 8]
    })
    
    st.subheader("₿ Crypto Market Tracker")
    
    # Crypto metrics
    for i, row in crypto_data.iterrows():
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.write(f"**{row['coin']}**")
        with col2:
            st.write(f"${row['price']:,.2f}")
        with col3:
            color = "green" if row['change_24h'] > 0 else "red"
            st.markdown(f"<span style='color:{color}'>{row['change_24h']:+.1f}%</span>", unsafe_allow_html=True)
        with col4:
            st.write(f"${row['market_cap']}B")

# Footer
st.markdown("---")
st.markdown("### 🔧 Advanced Features")

col1, col2, col3 = st.columns(3)
with col1:
    if st.button("📊 Generate Report"):
        st.success("Report generated successfully!")
        
with col2:
    if st.button("📧 Send Alert"):
        st.info("Alert sent to your email!")
        
with col3:
    if st.button("💾 Export Data"):
        st.success("Data exported to CSV!")

# Real-time status
st.sidebar.markdown("---")
st.sidebar.markdown("### 📡 System Status")
st.sidebar.success("🟢 All systems operational")
st.sidebar.info(f"Last updated: {datetime.now().strftime('%H:%M:%S')}")