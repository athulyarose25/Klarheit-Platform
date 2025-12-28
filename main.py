import streamlit as st

# --- 1. RESEARCH DATA ---
KNOWLEDGE_BASE = {
    "CVD_RISK": {
        "title": "VMS-Heart Connection",
        "evidence": "Source: Andrews 2024. Your cluster of frequent Hot Flashes and shortened sleep suggests an elevated cardiovascular stress response.",
        "action": "Discuss subclinical CVD risk screening with your GP."
    },
    "BP_STRESS": {
        "title": "Hypertension Signal",
        "evidence": "Source: Rimpilä 2024. Morning fatigue and elevated Systolic BP indicate potential endothelial changes.",
        "action": "Share your 7-day BP tracking log with your clinician."
    },
    "OPTIMAL": {
        "title": "Stable Baseline",
        "evidence": "Source: WAVS Study. Your biometrics align with a stabilized metabolic baseline.",
        "action": "Maintain current routine and monitor for shifts."
    }
}

# --- 2. CSS: ZERO TOP GAP & CENTERED LOGIN ---
st.set_page_config(page_title="KLARHEIT", layout="wide", initial_sidebar_state="collapsed")

st.markdown("""
    <style>
    /* 1. ELIMINATE ALL TOP PADDING/GAP */
    header, [data-testid="stHeader"], [data-testid="stToolbar"] { display: none !important; }
    
    .block-container {
        padding-top: 0rem !important;
        padding-bottom: 0rem !important;
        margin-top: -5rem !important; /* Forces the content to the very top */
    }

    [data-testid="stAppViewContainer"] {
        overflow: hidden !important;
        background-size: cover;
        background-position: center;
        animation: slideshow 30s infinite alternate ease-in-out;
    }

    @keyframes slideshow {
        0% { background-image: url('https://images.unsplash.com/photo-1544367567-0f2fcb009e0b?q=80&w=2000'); }
        50% { background-image: url('https://images.unsplash.com/photo-1515377905703-c4788e51af15?q=80&w=2000'); }
        100% { background-image: url('https://images.unsplash.com/photo-1512438248247-f0f2a5a8b7f0?q=80&w=2000'); }
    }

    [data-testid="stAppViewContainer"]::before {
        content: "";
        position: absolute;
        top: 0; left: 0; width: 100%; height: 100%;
        background: rgba(255, 252, 248, 0.75); 
        z-index: 0;
    }

    /* 2. LOGIN STYLING */
    h1 { color: #3D4B40 !important; font-family: 'Helvetica Neue', Arial; font-weight: 700 !important; font-size: 46px !important; letter-spacing: -2px; margin-bottom: 0px !important; }
    .tagline { color: #8E8B82; font-size: 14px; margin-bottom: 35px; }
    
    div[data-baseweb="input"] { 
        background-color: rgba(255, 255, 255, 0.9) !important; 
        border-radius: 8px !important; 
        border: 1px solid rgba(0,0,0,0.08) !important;
        min-width: 450px !important; 
    }

    .stButton>button { 
        background-color: #3D4B40 !important; 
        color: white !important; 
        border-radius: 40px !important; 
        height: 52px !important; 
        width: 200px !important; 
        font-weight: 600 !important;
        border: none !important; 
    }

    /* 3. DASHBOARD GLASS CARDS */
    .glass-card {
        background: rgba(255, 255, 255, 0.5);
        padding: 25px;
        border-radius: 20px;
        border: 1px solid rgba(255, 255, 255, 0.3);
        backdrop-filter: blur(10px);
        margin-bottom: 20px;
    }

    label { display: none !important; }
    </style>
    """, unsafe_allow_html=True)

# --- 3. SESSION LOGIC ---
if 'auth' not in st.session_state: 
    st.session_state.auth = False

# --- 4. THE LOGIN PAGE (CENTRAL & NO TOP GAP) ---
if not st.session_state.auth:
    _, col_mid, _ = st.columns([1, 1.2, 1])
    with col_mid:
        # Reduced spacers to account for the removed top gap
        for _ in range(10): st.write("") 
        st.markdown("<h1>KLARHEIT</h1>", unsafe_allow_html=True)
        st.markdown("<p class='tagline'>Empowering Menopause Intelligence</p>", unsafe_allow_html=True)
        user = st.text_input("User", value="Sabine", key="login_user")
        pw = st.text_input("Pass", type="password", value="123", key="login_pass")
        if st.button("Enter Platform"):
            st.session_state.auth = True
            st.session_state.user = user
            st.rerun()

# --- 5. DASHBOARD PAGE ---
else:
    # Re-enable scrolling for dashboard but keep top tight
    st.markdown("""<style>[data-testid="stAppViewContainer"] { overflow-y: auto !important; } .block-container { margin-top: -3rem !important; }</style>""", unsafe_allow_html=True)
    st.markdown("<div style='padding: 20px 80px; position: relative; z-index: 1;'>", unsafe_allow_html=True)
    
    l_head, r_head = st.columns([5, 1])
    l_head.markdown(f"<h2 style='color:#3D4B40; margin:0;'>Welcome, {st.session_state.user}</h2>", unsafe_allow_html=True)
    if r_head.button("Logout"): 
        st.session_state.auth = False
        st.rerun()

    st.markdown("<hr style='opacity: 0.1; margin: 20px 0;'>", unsafe_allow_html=True)
    
    col_input, col_brain = st.columns([1, 1.4], gap="large")

    with col_input:
        st.markdown("#### Vital Signals")
        vms = st.slider("Hot Flash Frequency", 0, 15, 7)
        sleep = st.slider("Sleep Duration (Hrs)", 3.0, 10.0, 5.5)
        bp = st.number_input("Systolic BP", 90, 180, 132) #
        
        if st.button("Sync with Brain"):
            st.toast("Intelligence Updated", icon="🧠")

    with col_brain:
        # Intelligence Logic
        key = "CVD_RISK" if (vms > 5 and sleep < 6) else ("BP_STRESS" if bp > 135 else "OPTIMAL")
        insight = KNOWLEDGE_BASE[key]

        st.markdown(f"""
            <div class="glass-card">
                <h5 style='color:#3D4B40; margin:0;'>🧠 Intelligence Insight</h5>
                <p style='font-size:18px; margin: 15px 0;'><b>{insight['title']}</b></p>
                <p style='font-size:14px; color:#444; line-height:1.6;'>{insight['evidence']}</p>
            </div>
        """, unsafe_allow_html=True)
        
        tab_journey, tab_brief = st.tabs(["Journey", "Doctor Brief"])
        
        with tab_journey:
            st.markdown("#### Your Intelligence Timeline")
            st.write("Phase: **Biometric Synchronization**")
            st.progress(65)
            st.markdown(f"* **Baseline established**: Dec 2024\n* **Spike Detected**: Today") #
            chart_data = {"Sleep": [7, 6, 5.5, 5.8, 5.5], "VMS": [2, 4, 8, 7, 7]}
            st.line_chart(chart_data)

        with tab_brief:
            st.text_area("Patient Summary", 
                        f"Status: {insight['title']}\nEvidence: {insight['evidence']}\n\nAction: {insight['action']}", 
                        height=200) #

    st.markdown("</div>", unsafe_allow_html=True)