import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import time
import random

# Page configuration
st.set_page_config(
    page_title="MAREYE Dashboard",
    page_icon="st.image(thalasea-logo.png)",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for dark theme with neon accents
st.markdown("""
<style>
    .main {
        background: linear-gradient(135deg, #0c1426 0%, #1a2332 100%);
        color: #ffffff;
    }
    
    .stApp {
        background: linear-gradient(135deg, #0c1426 0%, #1a2332 100%);
    }
    
    .dashboard-header {
        background: linear-gradient(90deg, #00d4ff 0%, #0099cc 50%, #006699 100%);
        padding: 20px;
        border-radius: 15px;
        margin-bottom: 30px;
        box-shadow: 0 0 20px rgba(0, 212, 255, 0.3);
    }
    
    .logo-container {
        text-align: center;
        margin-bottom: 20px;
    }
    
    .logo-placeholder {
        width: 120px;
        height: 120px;
        border: 2px dashed #00d4ff;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        margin: 0 auto;
        background: rgba(0, 212, 255, 0.1);
        color: #00d4ff;
        font-size: 14px;
        text-align: center;
    }
    
    .metric-card {
        background: linear-gradient(145deg, #1e2936 0%, #2a3441 100%);
        padding: 20px;
        border-radius: 15px;
        border: 1px solid #00d4ff;
        box-shadow: 0 0 15px rgba(0, 212, 255, 0.2);
        margin-bottom: 20px;
    }
    
    .drone-card {
        background: linear-gradient(145deg, #1a2332 0%, #243040 100%);
        padding: 15px;
        border-radius: 12px;
        border-left: 4px solid #00ff88;
        margin-bottom: 15px;
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.3);
    }
    
    .marbin-card {
        background: linear-gradient(145deg, #1a2332 0%, #243040 100%);
        padding: 15px;
        border-radius: 12px;
        border-left: 4px solid #ff6b35;
        margin-bottom: 15px;
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.3);
    }
    
    .buoy-card {
        background: linear-gradient(145deg, #1a2332 0%, #243040 100%);
        padding: 15px;
        border-radius: 12px;
        border-left: 4px solid #ffbe0b;
        margin-bottom: 15px;
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.3);
    }
    
    .status-online {
        color: #00ff88;
        font-weight: bold;
    }
    
    .status-warning {
        color: #ffbe0b;
        font-weight: bold;
    }
    
    .status-critical {
        color: #ff6b35;
        font-weight: bold;
    }
    
    .neon-text {
        text-shadow: 0 0 10px #00d4ff;
        color: #00d4ff;
    }
    
    .section-header {
        background: linear-gradient(90deg, #00ff88, #00d4ff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 24px;
        font-weight: bold;
        margin-bottom: 20px;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state for live data
if 'last_update' not in st.session_state:
    st.session_state.last_update = datetime.now()
if 'drone_data' not in st.session_state:
    st.session_state.drone_data = {}
if 'marbin_data' not in st.session_state:
    st.session_state.marbin_data = {}
if 'buoy_data' not in st.session_state:
    st.session_state.buoy_data = {}

# Function to generate random live data
def update_live_data():
    current_time = datetime.now()
    
    # Drone data
    st.session_state.drone_data = {
        'drone_1': {
            'status': 'Active',
            'battery': random.randint(65, 85),
            'area_covered': round(random.uniform(35, 40), 1),
            'lat': random.uniform(1.2, 1.6),
            'lng': random.uniform(103.6, 104.0),
            'detections': [
                {'type': 'Plastic', 'time': '14:39:32', 'severity': 'High'},
                {'type': 'Oil', 'time': '12:52:50', 'severity': 'Medium'},
                {'type': 'Plastic', 'time': '16:14:20', 'severity': 'High'},
                {'type': 'Oil', 'time': '10:30:05', 'severity': 'Low'}
            ]
        },
        'drone_2': {
            'status': 'Active',
            'battery': random.randint(70, 90),
            'area_covered': round(random.uniform(28, 35), 1),
            'lat': random.uniform(1.1, 1.5),
            'lng': random.uniform(103.5, 103.9),
            'detections': []
        },
        'drone_3': {
            'status': 'Returning',
            'battery': random.randint(15, 25),
            'area_covered': round(random.uniform(42, 48), 1),
            'lat': random.uniform(1.3, 1.7),
            'lng': random.uniform(103.7, 104.1),
            'detections': []
        }
    }
    
    # MarBin data
    st.session_state.marbin_data = {
        'marbin_1': {
            'oil_spill': random.randint(15, 25),
            'trash_collected': random.randint(65, 85),
            'battery': random.randint(90, 100),
            'status': 'Normal',
            'last_update': current_time.strftime("%H:%M:%S")
        },
        'marbin_2': {
            'oil_spill': random.randint(5, 15),
            'trash_collected': random.randint(85, 95),
            'battery': random.randint(25, 35),
            'status': 'Warning - Trash Full',
            'last_update': current_time.strftime("%H:%M:%S")
        },
        'marbin_3': {
            'oil_spill': random.randint(30, 45),
            'trash_collected': random.randint(40, 60),
            'battery': random.randint(75, 85),
            'status': 'Normal',
            'last_update': current_time.strftime("%H:%M:%S")
        }
    }
    
    # Buoy data
    st.session_state.buoy_data = {
        'buoy_1': {
            'ph': round(random.uniform(6.5, 7.5), 1),
            'salinity': round(random.uniform(28, 35), 1),
            'turbidity': round(random.uniform(100, 150), 0),
            'calcium': round(random.uniform(90, 110), 0),
            'magnesium': round(random.uniform(140, 160), 0),
            'do_levels': round(random.uniform(6, 8), 1),
            'ammonia': round(random.uniform(0.005, 0.015), 3),
            'temperature': round(random.uniform(24, 28), 1),
            'battery': random.randint(55, 65),
            'last_reading': current_time.strftime("%d-%m-%Y at %H:%M:%S")
        }
    }

# Auto-refresh every 10 seconds
if st.button("🔄 Refresh Data") or (datetime.now() - st.session_state.last_update).seconds > 10:
    update_live_data()
    st.session_state.last_update = datetime.now()
    st.rerun()

# Header
st.markdown("""
<div class="dashboard-header">
    <div class="logo-container">
        <div class="logo-placeholder">
            YOUR LOGO<br>IMAGE HERE
        </div>
        <h1 class="neon-text" style="text-align: center; margin-top: 15px;">MAREYE DASHBOARD</h1>
    </div>
</div>
""", unsafe_allow_html=True)

# Start button (like in your sketch)
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    if st.button("🚀 START MONITORING", use_container_width=True):
        st.success("✅ Monitoring System Activated!")
        update_live_data()

st.markdown("---")

# Main dashboard content
col1, col2, col3 = st.columns(3)

# DRONE Section
with col1:
    st.markdown('<div class="section-header">🚁 DRONE</div>', unsafe_allow_html=True)
    
    for drone_name, data in st.session_state.drone_data.items():
        status_class = "status-online" if data['status'] == 'Active' else "status-warning"
        
        st.markdown(f"""
        <div class="drone-card">
            <h4>{drone_name.replace('_', ' ').title()}</h4>
            <p><span class="{status_class}">● {data['status']}</span></p>
            <p>🔋 Battery: {data['battery']}%</p>
            <p>📍 Area Covered: {data['area_covered']} km²</p>
            <p>🌐 Location: {data['lat']:.3f}, {data['lng']:.3f}</p>
            <small>Updates every 10 seconds</small>
        </div>
        """, unsafe_allow_html=True)
        
        # Show detections for drone 1
        if drone_name == 'drone_1' and data['detections']:
            st.markdown("**Recent Detections:**")
            for detection in data['detections'][:3]:  # Show last 3 detections
                severity_color = {"High": "#ff6b35", "Medium": "#ffbe0b", "Low": "#00ff88"}
                st.markdown(f"🔴 {detection['type']} - {detection['time']} - <span style='color: {severity_color[detection['severity']]}'>{detection['severity']}</span>", unsafe_allow_html=True)

# MARBIN Section
with col2:
    st.markdown('<div class="section-header">🗑️ MARBIN</div>', unsafe_allow_html=True)
    
    # Location visualization (simplified radar-like display)
    fig_location = go.Figure()
    
    # Add circular grid
    theta = np.linspace(0, 2*np.pi, 100)
    for r in [0.3, 0.6, 1.0]:
        fig_location.add_trace(go.Scatterpolar(
            r=[r]*len(theta),
            theta=theta*180/np.pi,
            mode='lines',
            line=dict(color='rgba(0, 212, 255, 0.3)', width=1),
            showlegend=False
        ))
    
    # Add MarBin positions
    positions = [
        {'name': 'MarBin 1', 'r': 0.8, 'theta': 45, 'status': 'Normal'},
        {'name': 'MarBin 2', 'r': 0.6, 'theta': 180, 'status': 'Warning'},
        {'name': 'MarBin 3', 'r': 0.9, 'theta': 300, 'status': 'Normal'}
    ]
    
    for pos in positions:
        color = '#00ff88' if pos['status'] == 'Normal' else '#ff6b35'
        fig_location.add_trace(go.Scatterpolar(
            r=[pos['r']],
            theta=[pos['theta']],
            mode='markers+text',
            marker=dict(size=15, color=color),
            text=[pos['name']],
            textposition="top center",
            name=pos['name']
        ))
    
    fig_location.update_layout(
        polar=dict(
            bgcolor='rgba(0,0,0,0)',
            radialaxis=dict(visible=False, range=[0, 1]),
            angularaxis=dict(visible=False)
        ),
        showlegend=False,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        height=300,
        margin=dict(l=0, r=0, t=0, b=0)
    )
    
    st.plotly_chart(fig_location, use_container_width=True)
    
    # MarBin status cards
    for i, (marbin_name, data) in enumerate(st.session_state.marbin_data.items(), 1):
        status_class = "status-online" if data['status'] == 'Normal' else "status-critical"
        
        st.markdown(f"""
        <div class="marbin-card">
            <h4>🗑️ MarBin {i}</h4>
            <div style="display: flex; justify-content: space-between;">
                <div>
                    <p>Oil Spill: {data['oil_spill']}%</p>
                    <p>Trash: {data['trash_collected']}%</p>
                </div>
                <div>
                    <p>🔋 {data['battery']}%</p>
                    <p><span class="{status_class}">{data['status']}</span></p>
                </div>
            </div>
            <small>Last: {data['last_update']}</small>
        </div>
        """, unsafe_allow_html=True)

# SMART BUOY Section
with col3:
    st.markdown('<div class="section-header">📊 SMART BUOY</div>', unsafe_allow_html=True)
    
    buoy_data = st.session_state.buoy_data['buoy_1']
    
    st.markdown(f"""
    <div class="buoy-card">
        <h4>🌊 Smart Buoy 1</h4>
        <p><strong>Last Reading:</strong><br>{buoy_data['last_reading']}</p>
        <p><small>Updates every 10 minutes</small></p>
    </div>
    """, unsafe_allow_html=True)
    
    # Water quality metrics in a grid
    metrics = [
        ('pH', buoy_data['ph'], '7-14'),
        ('Salinity', f"{buoy_data['salinity']} ppt", '30-35'),
        ('Turbidity', f"{buoy_data['turbidity']} NTU", '< 250'),
        ('Calcium', f"{buoy_data['calcium']} mg/L", '100-200'),
        ('Magnesium', f"{buoy_data['magnesium']} mg/L", '1000+'),
        ('DO Levels', f"{buoy_data['do_levels']} mg/L", '6-14'),
        ('Ammonia', f"{buoy_data['ammonia']} mg/L", '< 1.0'),
        ('Temperature', f"{buoy_data['temperature']}°C", '25-30')
    ]
    
    # Create 2x4 grid for metrics
    for i in range(0, len(metrics), 2):
        metric_cols = st.columns(2)
        for j, (name, value, normal_range) in enumerate(metrics[i:i+2]):
            with metric_cols[j]:
                # Highlight turbidity if high
                card_class = "status-critical" if name == "Turbidity" and buoy_data['turbidity'] > 200 else "status-online"
                st.markdown(f"""
                <div style="background: rgba(26, 35, 50, 0.8); padding: 10px; border-radius: 8px; margin: 5px 0; border: 1px solid #00d4ff;">
                    <h6 style="margin: 0; color: #00d4ff;">{name}</h6>
                    <p style="margin: 5px 0; font-size: 18px; font-weight: bold;" class="{card_class}">{value}</p>
                    <small style="color: #888;">Range: {normal_range}</small>
                </div>
                """, unsafe_allow_html=True)

# Statistics Chart (Time Series)
st.markdown("---")
st.markdown('<div class="section-header">📈 STATISTICS</div>', unsafe_allow_html=True)

# Generate sample time series data
dates = pd.date_range(start='2024-08-21', end='2024-09-14', freq='D')
parameters = ['pH', 'Salinity', 'Turbidity', 'DO Levels', 'Ammonia', 'Calcium', 'Magnesium', 'Temperature']
colors = ['#00d4ff', '#ff6b35', '#ffbe0b', '#00ff88', '#ff006e', '#8338ec', '#3a86ff', '#06ffa5']

fig_stats = go.Figure()

for param, color in zip(parameters, colors):
    # Generate realistic trend data
    base_values = {
        'pH': 7, 'Salinity': 32, 'Turbidity': 120, 'DO Levels': 7,
        'Ammonia': 0.01, 'Calcium': 100, 'Magnesium': 150, 'Temperature': 26
    }
    
    values = []
    base = base_values[param]
    for i in range(len(dates)):
        noise = np.random.normal(0, base * 0.1)  # 10% noise
        values.append(base + noise)
    
    fig_stats.add_trace(go.Scatter(
        x=dates,
        y=values,
        mode='lines',
        name=param,
        line=dict(color=color, width=2),
        hovertemplate=f'<b>{param}</b><br>Date: %{{x}}<br>Value: %{{y:.2f}}<extra></extra>'
    ))

fig_stats.update_layout(
    title=dict(
        text="Water Quality Parameters Over Time",
        x=0.5,
        font=dict(color='#00d4ff', size=20)
    ),
    paper_bgcolor='rgba(0,0,0,0)',
    plot_bgcolor='rgba(26, 35, 50, 0.8)',
    font=dict(color='white'),
    xaxis=dict(
        gridcolor='rgba(0, 212, 255, 0.2)',
        title="Date",
        title_font=dict(color='#00d4ff')
    ),
    yaxis=dict(
        gridcolor='rgba(0, 212, 255, 0.2)',
        title="Values",
        title_font=dict(color='#00d4ff')
    ),
    legend=dict(
        bgcolor='rgba(26, 35, 50, 0.8)',
        bordercolor='#00d4ff',
        borderwidth=1
    ),
    height=400
)

st.plotly_chart(fig_stats, use_container_width=True)

# Authorities Section
st.markdown("---")
st.markdown('<div class="section-header">🏛️ AUTHORITIES</div>', unsafe_allow_html=True)

col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("""
    <div class="metric-card">
        <h4>📝 Report Incident / Complaint</h4>
        <p style="color: #ff6b35;">Make in English - Buat cantik sikit ayat</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Report form
    report_text = st.text_area("Write your report here:", height=150, placeholder="Describe the incident or complaint...")
    
    col_form1, col_form2 = st.columns([1, 1])
    with col_form1:
        st.file_uploader("📎 Add Media", type=['jpg', 'png', 'mp4', 'pdf'])
    with col_form2:
        if st.button("📤 SUBMIT", use_container_width=True):
            if report_text:
                st.success("✅ Report submitted successfully!")
                st.markdown("""
                <div style="background: linear-gradient(145deg, #1e2936 0%, #2a3441 100%); padding: 20px; border-radius: 15px; border: 1px solid #00ff88; margin-top: 20px;">
                    <h3 style="color: #00ff88;">We will review your report</h3>
                    <p>Thank you for concerning and help others</p>
                    <p style="color: #ff6b35;">> Bagi ayat cantik sikit</p>
                    <div style="border: 2px solid #ff6b35; padding: 15px; margin-top: 15px; border-radius: 10px;">
                        <h4 style="color: #ff6b35;">Bagi<br>Emoji<br>Thank you<br>Sini</h4>
                    </div>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.error("Please enter your report before submitting.")

with col2:
    st.markdown("""
    <div class="metric-card">
        <h4>ℹ️ System Notes</h4>
        <p><strong>Smart Buoy:</strong> Only if kajai ada demand</p>
        <p><strong>Focus:</strong> Laut pat tempat ada keperluan - aquaculture industry, tourism industry</p>
        <p><strong>Goal:</strong> Kecek murah sebab kalau fisheries industry, tak da water quality & range detect, jadi & perlau letak map location</p>
    </div>
    """, unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown(f"""
<div style="text-align: center; padding: 20px; color: #888;">
    <p>🌊 MAREYE Marine Pollution Detection System</p>
    <p>Last Updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
    <p>Status: <span style="color: #00ff88;">● ONLINE</span></p>
</div>
""", unsafe_allow_html=True)

# Auto-refresh script
st.markdown("""
<script>
    setInterval(function(){
        window.location.reload();
    }, 30000); // Refresh every 30 seconds
</script>
""", unsafe_allow_html=True)