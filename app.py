import streamlit as st

# --- PAGE CONFIG ---
st.set_page_config(page_title="Mechanical Toolset", page_icon="⚙️")

# --- CUSTOM CSS FOR MECHANICAL THEME ---
st.markdown("""
    <style>
    .main {
        background-image: url("https://www.transparenttextures.com/patterns/carbon-fibre.png");
        background-color: #1a1a1a;
        color: #e0e0e0;
    }
    .stApp {
        background: linear-gradient(rgba(0,0,0,0.7), rgba(0,0,0,0.7)), 
                    url("https://images.unsplash.com/photo-1504917595217-d4dc5ebe6122?auto=format&fit=crop&q=80&w=2070");
        background-size: cover;
    }
    h1, h2, h3 {
        color: #f39c12 !important;
        text-transform: uppercase;
        letter-spacing: 2px;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 24px;
    }
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        background-color: #333;
        border-radius: 5px 5px 0 0;
        color: white;
    }
    .footer {
        position: fixed;
        left: 0;
        bottom: 0;
        width: 100%;
        background-color: #2c3e50;
        color: #f39c12;
        text-align: center;
        padding: 10px;
        font-family: 'Courier New', Courier, monospace;
        border-top: 2px solid #f39c12;
    }
    </style>
    """, unsafe_allow_html=True)

# --- HEADER & PERSONAL INFO ---
st.title("⚙️ Mechanical Unit & Density Hub")
st.subheader("Developer Information")
st.info(f"**Name:** Ibrahim Shahid  \n**Registration Number:** 25-ME-40")

# --- APP LOGIC ---
tab1, tab2 = st.tabs(["Unit Converter", "Density Checker"])

with tab1:
    st.header("Mechanical Unit Converter")
    col1, col2 = st.columns(2)
    
    with col1:
        val = st.number_input("Enter Value", value=1.0)
        category = st.selectbox("Category", ["Pressure", "Length", "Force"])
        
    with col2:
        if category == "Pressure":
            unit = st.selectbox("Convert PSI to:", ["Bar", "Pascal (Pa)"])
            result = val * 0.0689476 if unit == "Bar" else val * 6894.76
            st.metric("Output", f"{round(result, 4)} {unit}")
            
        elif category == "Length":
            unit = st.selectbox("Convert Inches to:", ["Millimeters (mm)", "Meters (m)"])
            result = val * 25.4 if unit == "Millimeters (mm)" else val * 0.0254
            st.metric("Output", f"{round(result, 4)} {unit}")

        elif category == "Force":
            unit = st.selectbox("Convert Newtons to:", ["Pound-force (lbf)", "Kilonewtons (kN)"])
            result = val * 0.224809 if unit == "Pound-force (lbf)" else val / 1000
            st.metric("Output", f"{round(result, 4)} {unit}")

with tab2:
    st.header("Material Density Checker")
    materials = {
        "Steel": 7850,
        "Aluminum": 2700,
        "Copper": 8960,
        "Titanium": 4506,
        "Cast Iron": 7200
    }
    
    selected_material = st.selectbox("Select Material", list(materials.keys()))
    density = materials[selected_material]
    
    st.write(f"The standard density of **{selected_material}** is:")
    st.success(f"{density} kg/m³")
    
    volume = st.number_input("Enter Volume (m³)", value=1.0)
    mass = density * volume
    st.write(f"Total Mass: **{round(mass, 2)} kg**")

# --- STICKY FOOTER ---
st.markdown(f"""
    <div class="footer">
        Developed by: Ibrahim Shahid | Reg: 25-ME-40 | Mechanical Engineering Toolset v1.0
    </div>
    """, unsafe_allow_html=True)
