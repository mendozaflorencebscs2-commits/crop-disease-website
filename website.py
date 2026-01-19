import streamlit as st
from streamlit_option_menu import option_menu
import os

# Page configuration
st.set_page_config(
    page_title="AgriDiagnose - Crop Disease Detection",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Add custom styling
st.markdown("""
<style>
    .main {
        padding: 2rem;
    }
    .stMetricValue {
        color: #1b5e20 !important;
        font-weight: bold;
    }
    .stMetricLabel {
        color: #2e7d32 !important;
        font-weight: 600;
    }
    .stMetricDelta {
        color: #1b5e20 !important;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'current_page' not in st.session_state:
    st.session_state.current_page = "Home"
if 'diagnosis_result' not in st.session_state:
    st.session_state.diagnosis_result = None
if 'user_data' not in st.session_state:
    st.session_state.user_data = {
        'name': 'Farmer',
        'location': 'Demo Farm',
        'crops': ['Rice', 'Wheat']
    }

# Sidebar
with st.sidebar:
    # Logo and title
    st.markdown("""
    <div style="text-align: center; padding: 1rem 0 2rem 0;">
        <h1 style="color: #2E8B57; margin-bottom: 0.5rem;">🌱</h1>
        <h2 style="color: #2E8B57; margin: 0;">AgriDiagnose</h2>
        <p style="color: #666; font-size: 0.9rem; margin-top: 0.2rem;">Smart Farming Solutions</p>
    </div>
    """, unsafe_allow_html=True)

    # Navigation menu
    selected = option_menu(
        menu_title=None,
        options=["Home", "Diagnosis", "Dashboard", "Knowledge Base", "About"],
        icons=["house", "search", "bar-chart", "book", "info-circle"],
        menu_icon="cast",
        default_index=0,
        styles={
            "container": {"padding": "0!important", "background-color": "#f9f9f9"},
            "icon": {"color": "#2E8B57", "font-size": "20px"},
            "nav-link": {
                "font-size": "16px",
                "text-align": "left",
                "margin": "2px 0",
                "padding": "10px 15px",
                "--hover-color": "#e8f5e8",
                "border-radius": "8px",
                "color": "#1a1a1a",
                "font-weight": "500"
            },
            "nav-link-selected": {
                "background-color": "#2E8B57",
                "color": "white",
                "font-weight": "600"
            },
        }
    )

    # User profile section
    st.markdown("---")
    html_content = f"""<div style="background: linear-gradient(135deg, #f0fff0, #e0ffe0); padding: 1rem; border-radius: 10px; border-left: 4px solid #2E8B57;"><div style="display: flex; align-items: center; margin-bottom: 0.5rem;"><div style="background: #2E8B57; color: white; width: 40px; height: 40px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 20px; margin-right: 10px;">👨‍🌾</div><div><h4 style="margin: 0; color: #1b5e20;">Welcome, {st.session_state.user_data['name']}!</h4><p style="margin: 0; font-size: 0.8rem; color: #2e7d32;">{st.session_state.user_data['location']}</p></div></div><div style="margin-top: 0.5rem;"><p style="margin: 0; font-size: 0.9rem; color: #1b5e20;"><strong>🌾 Crops:</strong> {', '.join(st.session_state.user_data['crops'])}</p></div></div>"""
    st.markdown(html_content, unsafe_allow_html=True)

    # Quick stats
    st.markdown("---")
    st.markdown("### 📊 <span style='color: #2E8B57;'>Quick Stats</span>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.metric(
            label="<span style='color: #2E8B57; font-weight: 600;'>Today</span>".replace("'", ""), 
            value="42", 
            delta="<span style='color: #4CAF50;'>+8</span>".replace("'", "")
        )
    with col2:
        st.metric(
            label="<span style='color: #2E8B57; font-weight: 600;'>Accuracy</span>".replace("'", ""), 
            value="92%", 
            delta="<span style='color: #4CAF50;'>+2%</span>".replace("'", "")
        )

    # Weather widget
    st.markdown("---")
    st.markdown("### 🌤️ <span style='color: #2196F3;'>Weather</span>", unsafe_allow_html=True)

    weather_data = {
        "temp": "28°C",
        "condition": "Sunny",
        "humidity": "65%",
        "rain_chance": "10%"
    }

    html_content = f"""<div style="background: linear-gradient(135deg, #e3f2fd, #bbdefb); padding: 1rem; border-radius: 10px;"><div style="display: flex; justify-content: space-between; align-items: center;"><div><h2 style="margin: 0; color: #0d47a1;">{weather_data['temp']}</h2><p style="margin: 0; font-size: 0.9rem; color: #1565c0;">{weather_data['condition']}</p></div><div style="font-size: 2rem;">☀️</div></div><div style="margin-top: 0.5rem; font-size: 0.8rem;"><p style="margin: 0.2rem 0; color: #1565c0;">💧 <span style='color: #0d47a1; font-weight: 600;'>Humidity:</span> {weather_data['humidity']}</p><p style="margin: 0.2rem 0; color: #1565c0;">🌧️ <span style='color: #0d47a1; font-weight: 600;'>Rain chance:</span> {weather_data['rain_chance']}</p></div></div>"""
    st.markdown(html_content, unsafe_allow_html=True)

    # Language selector
    st.markdown("---")
    st.markdown("### 🌐 <span style='color: #9C27B0;'>Language</span>", unsafe_allow_html=True)
    language = st.selectbox("🌐 Language", ["English", "Spanish", "Hindi", "French", "Chinese"])

    # Quick actions
    st.markdown("---")
    st.markdown("### ⚡ <span style='color: #FF9800;'>Quick Actions</span>", unsafe_allow_html=True)

    if st.button("🔄 New Diagnosis", use_container_width=True):
        st.session_state.current_page = "Diagnosis"
        st.rerun()

    if st.button("📋 View History", use_container_width=True):
        st.session_state.current_page = "Dashboard"
        st.rerun()

# Main content area
def show_home():
    st.markdown("""
    <div style="text-align: center; padding: 3rem; background: linear-gradient(135deg, #2E8B57 0%, #3CB371 100%);
                color: white; border-radius: 15px; margin: 2rem 0;">
        <h1 style="font-size: 2.5rem; margin-bottom: 1rem;">🌱 Welcome to AgriDiagnose</h1>
        <p style="font-size: 1.2rem; max-width: 600px; margin: 0 auto; opacity: 0.95;">
            <span style="color: #FFE082;">AI-powered</span> crop disease detection system
        </p>
        <p style="font-size: 1.1rem; color: rgba(255,255,255,0.9);">
            Protect your crops with <span style="color: #81C784;">advanced technology</span> and 
            <span style="color: #FFD54F;">expert recommendations</span>
        </p>
        <div style="margin-top: 2rem;">
            <h2 style="font-size: 1.5rem; margin-bottom: 1rem;">🚀 System Features</h2>
            <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 1rem; margin-top: 1rem;">
                <div style="background: rgba(255,255,255,0.1); padding: 1rem; border-radius: 8px;">
                    <h3>🔍 AI Detection</h3>
                    <p>Advanced disease identification</p>
                </div>
                <div style="background: rgba(255,255,255,0.1); padding: 1rem; border-radius: 8px;">
                    <h3>📊 Analytics</h3>
                    <p>Comprehensive crop insights</p>
                </div>
                <div style="background: rgba(255,255,255,0.1); padding: 1rem; border-radius: 8px;">
                    <h3>🌤️ Weather</h3>
                    <p>Real-time weather data</p>
                </div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

def show_diagnosis():
    st.title("🔍 Disease Diagnosis")
    st.write("Upload plant leaf images for AI-powered disease detection.")
    
    uploaded_file = st.file_uploader("📁 Upload Image", type=["jpg", "jpeg", "png"])
    
    if uploaded_file is not None:
        st.image(uploaded_file, caption="Uploaded Image", use_column_width=True)
        st.success("Image uploaded successfully!")
        
        # AI Analysis Section
        st.markdown("---")
        st.markdown("### 🤖 AI Analysis")
        
        # Analysis button
        if st.button("🔍 Analyze Image", key="analyze", use_container_width=True):
            with st.spinner("🔄 Analyzing image..."):
                # Simulate API call
                st.success("✅ Analysis complete!")
                st.markdown("""
                <div style="background: linear-gradient(135deg, #e8f5e8, #f3f5f5); padding: 1rem; border-radius: 10px; margin: 1rem 0;">
                    <h4>🔍 Analysis Results</h4>
                    <div style="background: rgba(255,255,255,0.1); padding: 1rem; border-radius: 8px; margin-bottom: 1rem;">
                        <p><strong>🌾 Disease:</strong> Tomato Early Blight</p>
                        <p><strong>🎯 Confidence:</strong> 87.3%</p>
                        <p><strong>📊 Severity:</strong> Moderate</p>
                    </div>
                    <div style="background: rgba(255,255,255,0.1); padding: 1rem; border-radius: 8px; margin-bottom: 1rem;">
                        <h5>🌿 Treatment Recommendations:</h5>
                        <ul style="margin: 0; padding-left: 1rem;">
                            <li>🌿 Apply copper-based fungicide spray</li>
                            <li>💧 Increase air circulation around plants</li>
                            <li>🌾 Remove affected leaves immediately</li>
                            <li>📊 Apply preventive fungicide weekly</li>
                        </ul>
                    </div>
                </div>
                """, unsafe_allow_html=True)
        
        st.info("💡 Note: Full AI analysis requires backend API integration. Current simulation shows sample results.")
        
        # History section
        st.markdown("---")
        st.markdown("### 📊 Analysis History")
        
        # Sample history data
        history_data = [
            {
                "date": "2024-01-15 10:30",
                "disease": "Tomato Early Blight",
                "confidence": "87.3%",
                "image": "sample1.jpg",
                "status": "treated"
            },
            {
                "date": "2024-01-15 14:45",
                "disease": "Tomato Healthy",
                "confidence": "95.2%",
                "image": "sample2.jpg", 
                "status": "confirmed"
            }
        ]
        
        # Display history
        for i, record in enumerate(history_data, 1):
            st.markdown(f"""
                <div style="background: linear-gradient(135deg, #f0f0f0, #e8f5e8); padding: 1rem; border-radius: 10px; margin-bottom: 1rem;">
                    <div style="display: flex; justify-content: space-between; align-items: center;">
                        <div>
                            <p><strong>#{i}</strong> {record['date']}</p>
                            <p><strong>🌾 Disease:</strong> {record['disease']}</p>
                            <p><strong>🎯 Confidence:</strong> {record['confidence']}%</p>
                            <p><strong>📊 Status:</strong> {record['status']}</p>
                        </div>
                        <div>
                            <p><strong>📁 Image:</strong> {record['image']}</p>
                        </div>
                    </div>
                </div>
            """, unsafe_allow_html=True)

def show_dashboard():
    st.title("📊 Dashboard")
    st.write("View your diagnosis history and analytics.")
    
    # Analytics Section
    st.markdown("---")
    st.markdown("### 📈 Analytics Overview")
    
    # Sample analytics data
    analytics_data = {
        "total_analyses": 1247,
        "successful_detections": 1189,
        "accuracy_rate": "95.3%",
        "most_common_disease": "Tomato Early Blight",
        "treatment_success_rate": "89.7%"
    }
    
    # Display analytics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="� Total Analyses",
            value=analytics_data["total_analyses"],
            delta="📈 +15 this week"
        )
    
    with col2:
        st.metric(
            label="✅ Successful Detections",
            value=analytics_data["successful_detections"],
            delta="📈 +12 this week"
        )
    
    with col3:
        st.metric(
            label="🎯 Accuracy Rate",
            value=f"{analytics_data['accuracy_rate']}%",
            delta="📈 +0.2% this week"
        )
    
    with col4:
        st.metric(
            label="💊 Treatment Success",
            value=f"{analytics_data['treatment_success_rate']}%",
            delta="📈 +3.1% this week"
        )
    
    # Chart Section
    st.markdown("---")
    st.markdown("### 📈 Disease Distribution")
    
    # Sample chart data
    disease_counts = {
        "Tomato Early Blight": 342,
        "Tomato Healthy": 456,
        "Tomato Late Blight": 234,
        "Tomato Septoria Leaf Spot": 189,
        "Tomato Bacterial Spot": 156,
        "Tomato Spider Mites": 98,
        "Tomato Target Spot": 67
    }
    
    # Create bar chart
    import plotly.express as px
    import plotly.graph_objects as go
    
    fig = go.Figure(data=[
        go.Bar(
            x=list(disease_counts.keys()),
            y=list(disease_counts.values()),
            marker_color=['#2E8B57', '#FF9800', '#FFC107', '#FFEB3B', '#F44336'],
            text=list(disease_counts.keys()),
            hovertemplate='<b>%{text}</b>: %{y}<extra></extra>'
        )
    ])
    
    st.plotly_chart(fig, use_container_width=True)
    
    st.info("💡 Note: Full dashboard analytics would be enhanced with backend database integration.")

def show_knowledge_base():
    st.title("📚 Knowledge Base")
    st.write("Learn about crop diseases and treatments.")
    
    # Search functionality
    search_query = st.text_input("🔍 Search diseases...", key="search")
    
    # Sample knowledge base data
    knowledge_base = {
        "Tomato Early Blight": {
            "symptoms": "Circular lesions on leaves, yellowing, water-soaked spots",
            "causes": "Fungus Alternaria solani",
            "prevention": "Crop rotation, proper spacing, resistant varieties",
            "treatment": "Apply copper-based fungicides, remove affected leaves"
        },
        "Tomato Septoria Leaf Spot": {
            "symptoms": "Small water-soaked spots on leaves, yellowing between veins",
            "causes": "Fungus Septoria",
            "prevention": "Avoid overhead watering, use resistant varieties",
            "treatment": "Apply appropriate fungicides, improve air circulation"
        },
        "Tomato Late Blight": {
            "symptoms": "Large brown spots with concentric rings, leaf yellowing",
            "causes": "Fungus Alternaria",
            "prevention": "Remove infected plants, improve drainage",
            "treatment": "Apply systemic fungicides"
        }
    }
    
    # Filter and display results
    if search_query:
        filtered_diseases = {k: v for k, v in knowledge_base.items() if search_query.lower() in v['symptoms'].lower() or search_query.lower() in v['causes'].lower()}
        
        if filtered_diseases:
            st.markdown(f"### � Found: {len(filtered_diseases)} diseases matching '{search_query}'")
            
            for disease_name, disease_info in filtered_diseases.items():
                with st.expander(f"📋 {disease_name}", expanded=False):
                    st.markdown(f"""
                    <div style="background: linear-gradient(135deg, #e3f2fd, #bbdefb); padding: 1rem; border-radius: 10px; margin: 1rem 0;">
                        <h4 style="color: #1b5e20;">{disease_name}</h4>
                        <p><strong>🌿 Symptoms:</strong> {disease_info['symptoms']}</p>
                        <p><strong>🌾 Causes:</strong> {disease_info['causes']}</p>
                        <p><strong>💊 Prevention:</strong> {disease_info['prevention']}</p>
                        <p><strong>🌿 Treatment:</strong> {disease_info['treatment']}</p>
                    </div>
                    """, unsafe_allow_html=True)
        else:
            st.info("No diseases found matching your search query.")
    
    st.info("💡 Note: Knowledge base would be enhanced with backend API integration.")

def show_about():
    st.title("ℹ️ About")
    st.write("About AgriDiagnose system.")
    
    # System Information
    st.markdown("---")
    st.markdown("### 🌿 System Information")
    
    system_info = {
        "version": "1.0",
        "status": "Optimized",
        "features": [
            "🔍 AI Disease Detection",
            "📊 Analytics Dashboard",
            "📚 Knowledge Base",
            "🚀 Performance Optimizations",
            "� Backend API Integration"
        ],
        "technologies": [
            "Python",
            "FastAPI",
            "Streamlit",
            "TensorFlow",
            "SQLite",
            "PIL",
            "Plotly"
        ]
    }
    
    # Display system info
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### 📋 Version")
        st.markdown(f"**{system_info['version']}**")
    
    with col2:
        st.markdown("#### 🚀 Status")
        st.markdown(f"**{system_info['status']}**")
    
    st.markdown("---")
    st.markdown("### 🎯 Key Features")
    
    for feature in system_info["features"]:
        st.markdown(f"- **{feature}**")
    
    st.markdown("---")
    st.markdown("### 🛠️ Technologies Used")
    
    for tech in system_info["technologies"]:
        st.markdown(f"- **{tech}**")
    
    st.info("💡 Note: Full system integration with backend API provides real-time data and enhanced functionality.")

# Page routing
if selected == "Home":
    show_home()
elif selected == "Diagnosis":
    show_diagnosis()
elif selected == "Dashboard":
    show_dashboard()
elif selected == "Knowledge Base":
    show_knowledge_base()
elif selected == "About":
    show_about()

# Footer
st.markdown("""
<div style="margin-top: 5rem; padding: 2rem 0; background: linear-gradient(135deg, #2c3e50, #34495e); color: white; border-radius: 10px 10px 0 0;">
    <div style="max-width: 1200px; margin: 0 auto; padding: 0 2rem;">
        <div style="display: flex; flex-wrap: wrap; justify-content: space-between; gap: 2rem;">
            <div style="flex: 1; min-width: 250px;">
                <h3 style="color: #3CB371; margin-bottom: 1rem;">🌿 AgriDiagnose</h3>
                <p style="font-size: 0.9rem; line-height: 1.6;">Empowering farmers with AI technology for better crop health management and sustainable agriculture practices.</p>
            </div>
            <div style="flex: 1; min-width: 200px;">
                <h4 style="color: #3CB371; margin-bottom: 1rem;">Quick Links</h4>
                <ul style="list-style: none; padding: 0; margin: 0;">
                    <li style="margin-bottom: 0.5rem;"><a href="#" style="color: #ddd; text-decoration: none; font-size: 0.9rem;">🏠 Home</a></li>
                    <li style="margin-bottom: 0.5rem;"><a href="#" style="color: #ddd; text-decoration: none; font-size: 0.9rem;">🔍 Diagnosis</a></li>
                    <li style="margin-bottom: 0.5rem;"><a href="#" style="color: #ddd; text-decoration: none; font-size: 0.9rem;">📊 Dashboard</a></li>
                    <li style="margin-bottom: 0.5rem;"><a href="#" style="color: #ddd; text-decoration: none; font-size: 0.9rem;">📚 Knowledge Base</a></li>
                </ul>
            </div>
            <div style="flex: 1; min-width: 200px;">
                <h4 style="color: #3CB371; margin-bottom: 1rem;">Contact Us</h4>
                <p style="margin: 0.5rem 0; font-size: 0.9rem;">📧 support@agridiagnose.com</p>
                <p style="margin: 0.5rem 0; font-size: 0.9rem;">📞 +1 (555) 123-4567</p>
                <p style="margin: 0.5rem 0; font-size: 0.9rem;">📍 AgriTech Park, Innovation Drive</p>
            </div>
        </div>
        <div style="margin-top: 2rem; padding-top: 1rem; border-top: 1px solid #444; text-align: center;">
            <p style="margin: 0; font-size: 0.8rem; color: #aaa;">© 2024 AgriDiagnose. All rights reserved. | Made with ❤️ for Farmers Worldwide</p>
            <p style="margin: 0.5rem 0 0 0; font-size: 0.8rem; color: #aaa;">Version 1.0 | Optimized Website</p>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)
