import streamlit as st
import pandas as pd
from io import BytesIO

st.set_page_config(
    page_title="Smart Exam Seating",
    layout="wide",
    initial_sidebar_state="expanded",
    page_icon="🎓"
)

# ── Global CSS ──────────────────────────────────────────────────────────────
st.markdown("""
<style>
/* ── Google Font ── */
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@300;400;500;600;700&family=DM+Mono:wght@400;500&display=swap');

/* ── Reset & Base ── */
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    color: #0F172A;
}

/* ── Page Background ── */
.stApp {
    background: #F8FAFC;
    background-image:
        radial-gradient(ellipse at 20% 0%, rgba(37,99,235,0.06) 0%, transparent 55%),
        radial-gradient(ellipse at 80% 100%, rgba(30,58,138,0.05) 0%, transparent 55%);
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1E3A8A 0%, #1e3380 60%, #162a6e 100%) !important;
    border-right: none;
    box-shadow: 4px 0 24px rgba(30,58,138,0.18);
}

[data-testid="stSidebar"] * { color: #E0E7FF !important; }

[data-testid="stSidebar"] .stRadio > label {
    color: #93C5FD !important;
    font-size: 0.7rem;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    font-weight: 600;
    padding-bottom: 4px;
}

[data-testid="stSidebar"] .stRadio div[role="radiogroup"] {
    gap: 4px;
    display: flex;
    flex-direction: column;
}

[data-testid="stSidebar"] .stRadio div[role="radiogroup"] label {
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 10px;
    padding: 11px 16px;
    cursor: pointer;
    transition: all 0.22s ease;
    font-size: 0.9rem;
    font-weight: 500;
    color: #C7D2FE !important;
    display: flex;
    align-items: center;
}

[data-testid="stSidebar"] .stRadio div[role="radiogroup"] label:hover {
    background: rgba(255,255,255,0.12);
    border-color: rgba(255,255,255,0.22);
    color: #fff !important;
    transform: translateX(4px);
}

[data-testid="stSidebar"] .stRadio div[role="radiogroup"] label[data-checked="true"],
[data-testid="stSidebar"] .stRadio div[role="radiogroup"] label:has(input:checked) {
    background: rgba(255,255,255,0.15);
    border-color: rgba(147,197,253,0.5);
    color: #fff !important;
}

/* hide radio dots */
[data-testid="stSidebar"] .stRadio div[role="radiogroup"] input[type="radio"] {
    display: none !important;
}

/* ── Main content padding ── */
.block-container {
    padding: 2.2rem 2.8rem 3rem !important;
    max-width: 1280px;
}

/* ── Page Header ── */
.page-header {
    margin-bottom: 2rem;
    animation: fadeSlideDown 0.5s ease both;
}
.page-header h1 {
    font-size: 1.85rem;
    font-weight: 700;
    color: #0F172A;
    line-height: 1.2;
    letter-spacing: -0.02em;
}
.page-header p {
    margin-top: 6px;
    color: #475569;
    font-size: 0.95rem;
    font-weight: 400;
}
.page-header .badge {
    display: inline-block;
    background: #DBEAFE;
    color: #1E40AF;
    font-size: 0.7rem;
    font-weight: 600;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    padding: 3px 10px;
    border-radius: 999px;
    margin-bottom: 10px;
}

/* ── Cards ── */
.card {
    background: #fff;
    border-radius: 16px;
    padding: 28px 32px;
    box-shadow: 0 1px 3px rgba(15,23,42,0.06), 0 4px 16px rgba(15,23,42,0.06);
    border: 1px solid rgba(226,232,240,0.8);
    margin-bottom: 20px;
    animation: fadeUp 0.45s ease both;
}
.card-title {
    font-size: 1.05rem;
    font-weight: 650;
    color: #1E3A8A;
    margin-bottom: 18px;
    display: flex;
    align-items: center;
    gap: 8px;
    letter-spacing: -0.01em;
}
.card-title::after {
    content: '';
    flex: 1;
    height: 1px;
    background: linear-gradient(90deg, #E2E8F0, transparent);
    margin-left: 6px;
}

/* ── Stat Pills (Home) ── */
.stat-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 16px;
    margin-bottom: 20px;
    animation: fadeUp 0.5s ease 0.1s both;
}
.stat-card {
    background: linear-gradient(135deg, #EFF6FF 0%, #DBEAFE 100%);
    border: 1px solid #BFDBFE;
    border-radius: 14px;
    padding: 22px 24px;
    display: flex;
    flex-direction: column;
    gap: 6px;
    transition: transform 0.22s ease, box-shadow 0.22s ease;
}
.stat-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 8px 24px rgba(37,99,235,0.12);
}
.stat-icon { font-size: 1.6rem; }
.stat-label { font-size: 0.78rem; font-weight: 600; color: #1E40AF; text-transform: uppercase; letter-spacing: 0.08em; }
.stat-value { font-size: 1.1rem; font-weight: 700; color: #0F172A; }

/* ── Workflow Steps ── */
.workflow-steps {
    display: flex;
    flex-direction: column;
    gap: 10px;
    animation: fadeUp 0.5s ease 0.2s both;
}
.workflow-step {
    display: flex;
    align-items: flex-start;
    gap: 14px;
    padding: 14px 18px;
    background: #F8FAFC;
    border: 1px solid #E2E8F0;
    border-radius: 12px;
    transition: all 0.22s ease;
}
.workflow-step:hover {
    background: #EFF6FF;
    border-color: #BFDBFE;
    transform: translateX(4px);
}
.step-num {
    width: 28px; height: 28px;
    background: linear-gradient(135deg, #2563EB, #1D4ED8);
    color: #fff;
    border-radius: 50%;
    display: flex; align-items: center; justify-content: center;
    font-size: 0.75rem; font-weight: 700;
    flex-shrink: 0;
}
.step-text { font-size: 0.88rem; color: #334155; line-height: 1.5; padding-top: 3px; }

/* ── Buttons ── */
.stButton > button {
    background: linear-gradient(135deg, #2563EB 0%, #1D4ED8 100%) !important;
    color: #fff !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.55rem 1.4rem !important;
    font-size: 0.875rem !important;
    font-weight: 600 !important;
    font-family: 'DM Sans', sans-serif !important;
    letter-spacing: 0.01em !important;
    box-shadow: 0 2px 8px rgba(37,99,235,0.28), 0 1px 2px rgba(37,99,235,0.2) !important;
    transition: all 0.2s ease !important;
    cursor: pointer !important;
}
.stButton > button:hover {
    background: linear-gradient(135deg, #1D4ED8 0%, #1e40af 100%) !important;
    box-shadow: 0 4px 16px rgba(37,99,235,0.38), 0 2px 4px rgba(37,99,235,0.25) !important;
    transform: translateY(-1px) !important;
}
.stButton > button:active { transform: translateY(0) !important; }
.stButton > button[disabled] {
    background: #94A3B8 !important;
    box-shadow: none !important;
    cursor: not-allowed !important;
    transform: none !important;
}

/* ── Download Button ── */
.stDownloadButton > button {
    background: linear-gradient(135deg, #16A34A 0%, #15803D 100%) !important;
    color: #fff !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
    font-family: 'DM Sans', sans-serif !important;
    box-shadow: 0 2px 8px rgba(22,163,74,0.28) !important;
    transition: all 0.2s ease !important;
}
.stDownloadButton > button:hover {
    background: linear-gradient(135deg, #15803D 0%, #166534 100%) !important;
    box-shadow: 0 4px 16px rgba(22,163,74,0.38) !important;
    transform: translateY(-1px) !important;
}

/* ── Inputs & Selects ── */
.stTextInput > div > div > input,
.stSelectbox > div > div,
.stNumberInput > div > div > input,
.stDateInput > div > div > input,
.stTimeInput > div > div > input {
    border: 1.5px solid #E2E8F0 !important;
    border-radius: 10px !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.875rem !important;
    color: #0F172A !important;
    background: #FFFFFF !important;
    padding: 10px 14px !important;
    box-shadow: 0 1px 3px rgba(15,23,42,0.04) !important;
    transition: border-color 0.2s ease, box-shadow 0.2s ease !important;
}
.stTextInput > div > div > input:focus,
.stNumberInput > div > div > input:focus {
    border-color: #2563EB !important;
    box-shadow: 0 0 0 3px rgba(37,99,235,0.12) !important;
    outline: none !important;
}

.stTextInput label, .stSelectbox label, .stNumberInput label,
.stDateInput label, .stTimeInput label, .stFileUploader label {
    font-size: 0.82rem !important;
    font-weight: 600 !important;
    color: #374151 !important;
    letter-spacing: 0.01em !important;
    margin-bottom: 5px !important;
}

/* ── File Uploader ── */
[data-testid="stFileUploader"] {
    border: 2px dashed #BFDBFE !important;
    border-radius: 12px !important;
    background: #EFF6FF !important;
    padding: 20px !important;
    transition: all 0.22s ease !important;
}
[data-testid="stFileUploader"]:hover {
    border-color: #2563EB !important;
    background: #DBEAFE !important;
}

/* ── Alerts (success / error / warning / info) ── */
.stSuccess, [data-testid="stNotification"][data-type="success"] {
    background: #F0FDF4 !important;
    border: 1px solid #86EFAC !important;
    border-left: 4px solid #16A34A !important;
    border-radius: 10px !important;
    color: #166534 !important;
}
.stError, [data-testid="stNotification"][data-type="error"] {
    background: #FEF2F2 !important;
    border: 1px solid #FCA5A5 !important;
    border-left: 4px solid #DC2626 !important;
    border-radius: 10px !important;
    color: #991B1B !important;
}
.stWarning, [data-testid="stNotification"][data-type="warning"] {
    background: #FFFBEB !important;
    border: 1px solid #FCD34D !important;
    border-left: 4px solid #D97706 !important;
    border-radius: 10px !important;
    color: #92400E !important;
}
.stInfo, [data-testid="stNotification"][data-type="info"] {
    background: #EFF6FF !important;
    border: 1px solid #BFDBFE !important;
    border-left: 4px solid #2563EB !important;
    border-radius: 10px !important;
    color: #1E40AF !important;
}

/* ── Tables ── */
.stTable table, [data-testid="stTable"] table {
    width: 100%;
    border-collapse: separate;
    border-spacing: 0;
    border-radius: 12px;
    overflow: hidden;
    box-shadow: 0 1px 3px rgba(15,23,42,0.07);
    font-size: 0.85rem;
}
.stTable table thead tr th,
[data-testid="stTable"] table thead tr th {
    background: #1E3A8A !important;
    color: #E0E7FF !important;
    font-weight: 600;
    padding: 12px 16px !important;
    text-align: left;
    font-size: 0.78rem;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    border: none;
}
.stTable table tbody tr td,
[data-testid="stTable"] table tbody tr td {
    padding: 11px 16px !important;
    border-bottom: 1px solid #F1F5F9 !important;
    color: #334155;
    background: #fff;
}
.stTable table tbody tr:nth-child(even) td,
[data-testid="stTable"] table tbody tr:nth-child(even) td {
    background: #F8FAFC !important;
}
.stTable table tbody tr:hover td,
[data-testid="stTable"] table tbody tr:hover td {
    background: #EFF6FF !important;
}
.stTable table tbody tr:last-child td { border-bottom: none !important; }

/* ── Section Divider ── */
hr { border: none; border-top: 1px solid #E2E8F0; margin: 1.5rem 0; }

/* ── Bench Card (Seating Layout) ── */
.bench-card {
    background: #fff;
    border: 1px solid #E2E8F0;
    border-radius: 14px;
    padding: 20px 22px;
    margin-bottom: 14px;
    box-shadow: 0 1px 4px rgba(15,23,42,0.05);
    animation: fadeUp 0.35s ease both;
}
.bench-header {
    font-size: 0.78rem;
    font-weight: 700;
    color: #1E3A8A;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    margin-bottom: 12px;
    display: flex;
    align-items: center;
    gap: 8px;
}
.bench-header span {
    background: #DBEAFE;
    color: #1E40AF;
    padding: 2px 10px;
    border-radius: 999px;
    font-size: 0.72rem;
}
.seat-pill {
    background: linear-gradient(135deg, #EFF6FF, #DBEAFE);
    border: 1px solid #BFDBFE;
    border-radius: 10px;
    padding: 12px 14px;
    font-size: 0.82rem;
    color: #1E40AF;
    font-weight: 500;
    text-align: center;
    transition: all 0.2s ease;
    min-height: 58px;
    display: flex;
    flex-direction: column;
    justify-content: center;
}
.seat-pill:hover {
    background: linear-gradient(135deg, #DBEAFE, #BFDBFE);
    transform: translateY(-2px);
    box-shadow: 0 4px 12px rgba(37,99,235,0.12);
}
.seat-label {
    font-size: 0.68rem;
    font-weight: 700;
    color: #2563EB;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-bottom: 3px;
}
.seat-empty {
    background: #F8FAFC;
    border: 1px dashed #CBD5E1;
    color: #94A3B8;
    font-size: 0.8rem;
}

/* ── Sidebar Logo / Brand ── */
.sidebar-brand {
    padding: 8px 0 24px 0;
    text-align: center;
    border-bottom: 1px solid rgba(255,255,255,0.1);
    margin-bottom: 20px;
}
.sidebar-brand .logo-icon { font-size: 2.2rem; margin-bottom: 6px; }
.sidebar-brand h2 {
    font-size: 1.05rem;
    font-weight: 700;
    color: #fff !important;
    letter-spacing: -0.01em;
    line-height: 1.2;
}
.sidebar-brand p {
    font-size: 0.72rem;
    color: #93C5FD !important;
    margin-top: 3px;
}
.sidebar-nav-label {
    font-size: 0.68rem;
    font-weight: 700;
    color: #93C5FD !important;
    text-transform: uppercase;
    letter-spacing: 0.12em;
    padding: 0 4px;
    margin-bottom: 8px;
}

/* ── Animations ── */
@keyframes fadeSlideDown {
    from { opacity: 0; transform: translateY(-18px); }
    to   { opacity: 1; transform: translateY(0); }
}
@keyframes fadeUp {
    from { opacity: 0; transform: translateY(14px); }
    to   { opacity: 1; transform: translateY(0); }
}
@keyframes pulse {
    0%, 100% { box-shadow: 0 0 0 0 rgba(37,99,235,0.25); }
    50% { box-shadow: 0 0 0 6px rgba(37,99,235,0); }
}

/* ── Metric Cards ── */
.metric-row {
    display: flex;
    gap: 14px;
    margin-bottom: 20px;
    flex-wrap: wrap;
}
.metric-pill {
    background: #fff;
    border: 1px solid #E2E8F0;
    border-radius: 12px;
    padding: 14px 22px;
    display: flex;
    align-items: center;
    gap: 10px;
    box-shadow: 0 1px 3px rgba(15,23,42,0.05);
    animation: fadeUp 0.4s ease both;
    flex: 1;
    min-width: 180px;
}
.metric-pill .m-icon { font-size: 1.5rem; }
.metric-pill .m-body { display: flex; flex-direction: column; }
.metric-pill .m-val { font-size: 1.25rem; font-weight: 700; color: #0F172A; }
.metric-pill .m-lbl { font-size: 0.72rem; font-weight: 600; color: #64748B; text-transform: uppercase; letter-spacing: 0.07em; }

/* ── Search Result ── */
.search-result {
    background: linear-gradient(135deg, #F0FDF4 0%, #DCFCE7 100%);
    border: 1px solid #86EFAC;
    border-left: 4px solid #16A34A;
    border-radius: 12px;
    padding: 20px 24px;
    animation: fadeUp 0.35s ease both;
}
.search-result h3 {
    color: #166534;
    font-size: 1rem;
    font-weight: 700;
    margin-bottom: 12px;
    display: flex;
    align-items: center;
    gap: 6px;
}
.result-row {
    display: flex;
    gap: 8px;
    align-items: baseline;
    margin-bottom: 6px;
}
.result-key {
    font-size: 0.78rem;
    font-weight: 700;
    color: #15803D;
    text-transform: uppercase;
    letter-spacing: 0.07em;
    min-width: 110px;
}
.result-val {
    font-size: 0.9rem;
    font-weight: 500;
    color: #166534;
    font-family: 'DM Mono', monospace;
}

/* ── Exam Info Banner ── */
.exam-banner {
    background: linear-gradient(135deg, #1E3A8A 0%, #1e40af 100%);
    border-radius: 14px;
    padding: 18px 24px;
    margin-bottom: 22px;
    display: flex;
    flex-wrap: wrap;
    gap: 18px;
    animation: fadeSlideDown 0.4s ease both;
}
.exam-banner-item {
    display: flex;
    flex-direction: column;
    gap: 2px;
}
.exam-banner-label {
    font-size: 0.68rem;
    font-weight: 700;
    color: #93C5FD;
    text-transform: uppercase;
    letter-spacing: 0.1em;
}
.exam-banner-val {
    font-size: 0.92rem;
    font-weight: 600;
    color: #fff;
}

/* ── Streamlit overrides ── */
[data-testid="stVerticalBlock"] { gap: 0.9rem; }
div[data-testid="stHorizontalBlock"] { gap: 1rem; }
.element-container { animation: fadeUp 0.3s ease both; }

/* ── Hide Streamlit branding ── */
#MainMenu, footer, header { visibility: hidden; }
[data-testid="stToolbar"] { display: none; }
</style>
""", unsafe_allow_html=True)

# ── Sidebar ─────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div class="sidebar-brand">
        <div class="logo-icon">🎓</div>
        <h2>Smart Exam Seating</h2>
        <p>Allotment System</p>
    </div>
    <div class="sidebar-nav-label">Navigation</div>
    """, unsafe_allow_html=True)

    menu = st.radio(
        "Navigation",
        ["🏠  Home", "📋  Exam Details", "👤  Add Students", "🏫  Add Rooms",
         "📊  Generate Seating", "🔍  Search Student"],
        label_visibility="collapsed"
    )
    menu = menu.split("  ", 1)[1]  # strip icon prefix

    st.markdown("""
    <div style="position:absolute;bottom:24px;left:0;right:0;padding:0 24px;">
        <div style="border-top:1px solid rgba(255,255,255,0.1);padding-top:16px;">
            <p style="font-size:0.72rem;color:#64748B !important;text-align:center;">
                © 2025 Smart Exam Seating
            </p>
        </div>
    </div>
    """, unsafe_allow_html=True)

# ── HOME ─────────────────────────────────────────────────────────────────────
if menu == "Home":
    st.markdown("""
    <div class="page-header">
        <div class="badge">Admin Dashboard</div>
        <h1>🎓 Smart Exam Seating Allotment System</h1>
        <p>Generate professional exam seating arrangements automatically — fast, fair, and friction-free.</p>
    </div>
    """, unsafe_allow_html=True)

    # Quick-stats row
    total_students = len(st.session_state.get("students", []))
    total_rooms = len(st.session_state.get("rooms", []))
    total_capacity = sum(r["Total Capacity"] for r in st.session_state.get("rooms", []))
    seating_generated = len(st.session_state.get("seating", []))

    st.markdown(f"""
    <div class="stat-grid">
        <div class="stat-card">
            <div class="stat-icon">👤</div>
            <div class="stat-label">Students</div>
            <div class="stat-value">{total_students}</div>
        </div>
        <div class="stat-card">
            <div class="stat-icon">🏫</div>
            <div class="stat-label">Rooms</div>
            <div class="stat-value">{total_rooms}</div>
        </div>
        <div class="stat-card">
            <div class="stat-icon">💺</div>
            <div class="stat-label">Total Capacity</div>
            <div class="stat-value">{total_capacity}</div>
        </div>
        <div class="stat-card">
            <div class="stat-icon">📊</div>
            <div class="stat-label">Benches Allotted</div>
            <div class="stat-value">{seating_generated}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns([1.1, 1])

    with col1:
        st.markdown("""
        <div class="card">
            <div class="card-title">✨ Key Features</div>
        </div>
        """, unsafe_allow_html=True)
        features = [
            ("📁", "Upload student details via Excel or CSV"),
            ("🏫", "Configure rooms with custom bench layouts"),
            ("🔀", "Automatic branch-interleaving to prevent clustering"),
            ("📊", "Visual classroom layout with bench-wise view"),
            ("📥", "Download room-wise Excel seating plan"),
            ("🔍", "Instant student seat search by roll number"),
        ]
        for icon, text in features:
            st.markdown(f"""
            <div class="workflow-step">
                <div style="font-size:1.2rem">{icon}</div>
                <div class="step-text">{text}</div>
            </div>
            """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="card">
            <div class="card-title">🗺️ Workflow</div>
        </div>
        """, unsafe_allow_html=True)
        steps = [
            "Enter exam name, subject, date & time",
            "Upload student Excel file (or add manually)",
            "Add exam room details and bench count",
            "Generate seating — branch-interleaved automatically",
            "Download room-wise Excel file",
            "Search any student's seat by roll number",
        ]
        for i, step in enumerate(steps, 1):
            st.markdown(f"""
            <div class="workflow-step">
                <div class="step-num">{i}</div>
                <div class="step-text">{step}</div>
            </div>
            """, unsafe_allow_html=True)

# ── EXAM DETAILS ─────────────────────────────────────────────────────────────
elif menu == "Exam Details":
    st.markdown("""
    <div class="page-header">
        <div class="badge">Configuration</div>
        <h1>📋 Exam Details</h1>
        <p>Set up the examination metadata for this seating session.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="card"><div class="card-title">📝 Examination Information</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        exam_name = st.text_input("Exam Name", placeholder="e.g. 5th Semester Examinations 2025")
        exam_date = st.date_input("Exam Date")
    with col2:
        subject = st.text_input("Subject Name", placeholder="e.g. Data Structures and Algorithms")
        exam_time = st.time_input("Exam Time")

    st.markdown("</div>", unsafe_allow_html=True)

    if st.button("💾  Save Exam Details"):
        if exam_name.strip() == "" or subject.strip() == "":
            st.error("⚠️ Please enter both exam name and subject before saving.")
        else:
            st.session_state.exam_details = {
                "Exam Name": exam_name.strip(),
                "Subject": subject.strip(),
                "Exam Date": str(exam_date),
                "Exam Time": str(exam_time)
            }
            st.success("✅ Exam details saved successfully!")

    if "exam_details" in st.session_state:
        d = st.session_state.exam_details
        st.markdown(f"""
        <div class="exam-banner">
            <div class="exam-banner-item">
                <span class="exam-banner-label">Exam Name</span>
                <span class="exam-banner-val">{d['Exam Name']}</span>
            </div>
            <div class="exam-banner-item">
                <span class="exam-banner-label">Subject</span>
                <span class="exam-banner-val">{d['Subject']}</span>
            </div>
            <div class="exam-banner-item">
                <span class="exam-banner-label">Date</span>
                <span class="exam-banner-val">{d['Exam Date']}</span>
            </div>
            <div class="exam-banner-item">
                <span class="exam-banner-label">Time</span>
                <span class="exam-banner-val">{d['Exam Time']}</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

# ── ADD STUDENTS ─────────────────────────────────────────────────────────────
elif menu == "Add Students":
    st.markdown("""
    <div class="page-header">
        <div class="badge">Data Entry</div>
        <h1>👤 Add Students</h1>
        <p>Upload an Excel/CSV file or add students one by one manually.</p>
    </div>
    """, unsafe_allow_html=True)

    if "students" not in st.session_state:
        st.session_state.students = []

    # Upload section
    st.markdown('<div class="card"><div class="card-title">📁 Upload Student File</div>', unsafe_allow_html=True)
    uploaded_file = st.file_uploader(
        "Upload Excel or CSV (columns: Roll Number, Name, Branch)",
        type=["xlsx", "csv"]
    )
    if uploaded_file is not None:
        if uploaded_file.name.endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)

        required_columns = ["Roll Number", "Name", "Branch"]
        if all(column in df.columns for column in required_columns):
            df = df[required_columns]
            df["Roll Number"] = df["Roll Number"].astype(str).str.strip().str.upper()
            df["Name"] = df["Name"].astype(str).str.strip()
            df["Branch"] = df["Branch"].astype(str).str.strip().str.upper()

            if df["Roll Number"].duplicated().any():
                st.error("❌ Duplicate roll numbers found in the uploaded file.")
            else:
                st.session_state.students = df.to_dict("records")
                st.success(f"✅ {len(st.session_state.students)} students uploaded successfully!")
        else:
            st.error("❌ File must contain columns: Roll Number, Name, Branch")
    st.markdown("</div>", unsafe_allow_html=True)

    # Manual add section
    st.markdown('<div class="card"><div class="card-title">✍️ Add Student Manually</div>', unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)
    with col1:
        roll_no = st.text_input("Roll Number", placeholder="e.g. 4VV24CS001")
    with col2:
        name = st.text_input("Student Name", placeholder="e.g. Riya Sharma")
    with col3:
        branch = st.selectbox("Branch", ["CSE", "ISE", "ECE", "EEE"])

    if st.button("➕  Add Student"):
        roll_no_clean = roll_no.strip().upper()
        name_clean = name.strip()
        existing_rolls = [s["Roll Number"] for s in st.session_state.students]

        if roll_no_clean == "" or name_clean == "":
            st.error("⚠️ Please fill all fields.")
        elif not roll_no_clean.startswith("4VV24"):
            st.error("❌ Roll number must start with 4VV24.")
        elif any(char.isdigit() for char in name_clean):
            st.error("❌ Name should not contain numbers.")
        elif roll_no_clean in existing_rolls:
            st.error("❌ This roll number already exists.")
        else:
            st.session_state.students.append({
                "Roll Number": roll_no_clean,
                "Name": name_clean,
                "Branch": branch
            })
            st.success(f"✅ {name_clean} added successfully!")
    st.markdown("</div>", unsafe_allow_html=True)

    # Records table
    if st.session_state.students:
        count = len(st.session_state.students)
        st.markdown(f"""
        <div class="card">
            <div class="card-title">📋 Student Records
                <span style="font-size:0.75rem;background:#DBEAFE;color:#1E40AF;padding:2px 10px;border-radius:999px;font-weight:600;margin-left:8px;">{count} students</span>
            </div>
        """, unsafe_allow_html=True)
        st.table(st.session_state.students)
        st.markdown("</div>", unsafe_allow_html=True)

        if st.button("🗑️  Delete All Students"):
            st.session_state.students = []
            st.session_state.seating = []
            st.success("✅ All student records cleared.")

# ── ADD ROOMS ─────────────────────────────────────────────────────────────────
elif menu == "Add Rooms":
    st.markdown("""
    <div class="page-header">
        <div class="badge">Room Setup</div>
        <h1>🏫 Add Rooms</h1>
        <p>Configure examination rooms and their seating capacity.</p>
    </div>
    """, unsafe_allow_html=True)

    if "rooms" not in st.session_state:
        st.session_state.rooms = []

    st.markdown('<div class="card"><div class="card-title">🏗️ Room Configuration</div>', unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)
    with col1:
        room_no = st.text_input("Room Number", placeholder="e.g. LAB-101")
    with col2:
        benches = st.number_input("Number of Benches", min_value=1, step=1, value=10)
    with col3:
        students_per_bench = st.number_input("Students Per Bench", min_value=1, max_value=3, step=1, value=2)

    capacity_preview = int(benches) * int(students_per_bench)
    st.markdown(f"""
    <div style="margin-top:10px;padding:10px 16px;background:#F0FDF4;border:1px solid #86EFAC;
                border-radius:10px;font-size:0.85rem;color:#166534;font-weight:500;">
        💡 Total capacity for this room: <strong>{capacity_preview} students</strong>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

    if st.button("➕  Save Room"):
        room_no_clean = room_no.strip().upper()
        existing_rooms = [r["Room Number"] for r in st.session_state.rooms]
        if room_no_clean == "":
            st.error("⚠️ Please enter a room number.")
        elif room_no_clean in existing_rooms:
            st.error("❌ This room number already exists.")
        else:
            st.session_state.rooms.append({
                "Room Number": room_no_clean,
                "Benches": int(benches),
                "Students Per Bench": int(students_per_bench),
                "Total Capacity": int(benches) * int(students_per_bench)
            })
            st.success(f"✅ Room {room_no_clean} added with capacity {int(benches) * int(students_per_bench)}.")

    if st.session_state.rooms:
        total_cap = sum(r["Total Capacity"] for r in st.session_state.rooms)
        st.markdown(f"""
        <div class="card">
            <div class="card-title">🏫 Room Records
                <span style="font-size:0.75rem;background:#DBEAFE;color:#1E40AF;padding:2px 10px;border-radius:999px;font-weight:600;margin-left:8px;">
                    {len(st.session_state.rooms)} rooms · {total_cap} seats total
                </span>
            </div>
        """, unsafe_allow_html=True)
        st.table(st.session_state.rooms)
        st.markdown("</div>", unsafe_allow_html=True)
    import math

    st.markdown("""
    <div class="card">
        <div class="card-title">📊 Room Requirement Calculator</div>
    </div>
    """, unsafe_allow_html=True)

    student_count = st.number_input(
        "Enter Total Students",
        min_value=1,
        step=1,
        key="student_count_calc"
    )

    room_capacity = st.number_input(
        "Students Per Room",
        min_value=1,
        value=40,
        key="room_capacity_calc"
    )

    students_per_bench = st.number_input(
        "Students Per Bench",
        min_value=1,
        value=2,
        key="students_per_bench_calc"
    )

    if st.button("📊 Calculate Requirement"):

        full_rooms = student_count // room_capacity
        remaining_students = student_count % room_capacity

        additional_benches = 0

        if remaining_students > 0:
            additional_benches = math.ceil(
                remaining_students / students_per_bench
            )

        st.success(f"🏫 Full Rooms Required: {full_rooms}")

        if additional_benches > 0:
            st.info(f"🪑 Additional Benches Required: {additional_benches}")
        else:
            st.info("✅ No extra benches required.")

    if st.button("🗑️  Delete All Rooms"):
            st.session_state.rooms = []
            st.session_state.seating = []
            st.success("✅ All room records cleared.")

# ── GENERATE SEATING ──────────────────────────────────────────────────────────
elif menu == "Generate Seating":
    st.markdown("""
    <div class="page-header">
        <div class="badge">Core Feature</div>
        <h1>📊 Generate Seating Arrangement</h1>
        <p>Automatically allocate seats ensuring different branches sit adjacent to each other.</p>
    </div>
    """, unsafe_allow_html=True)

    # Exam info banner
    if "exam_details" in st.session_state:
        d = st.session_state.exam_details
        st.markdown(f"""
        <div class="exam-banner">
            <div class="exam-banner-item">
                <span class="exam-banner-label">Exam</span>
                <span class="exam-banner-val">{d['Exam Name']}</span>
            </div>
            <div class="exam-banner-item">
                <span class="exam-banner-label">Subject</span>
                <span class="exam-banner-val">{d['Subject']}</span>
            </div>
            <div class="exam-banner-item">
                <span class="exam-banner-label">Date</span>
                <span class="exam-banner-val">{d['Exam Date']}</span>
            </div>
            <div class="exam-banner-item">
                <span class="exam-banner-label">Time</span>
                <span class="exam-banner-val">{d['Exam Time']}</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.warning("ℹ️ Exam details not set yet. You can still generate seating.")

    if "students" not in st.session_state or len(st.session_state.students) == 0:
        st.warning("⚠️ Please add students first before generating seating.")
    elif "rooms" not in st.session_state or len(st.session_state.rooms) == 0:
        st.warning("⚠️ Please add rooms first before generating seating.")
    else:
        total_students = len(st.session_state.students)
        total_capacity = sum(room["Total Capacity"] for room in st.session_state.rooms)

        # Metric pills
        st.markdown(f"""
        <div class="metric-row">
            <div class="metric-pill">
                <div class="m-icon">👤</div>
                <div class="m-body">
                    <span class="m-val">{total_students}</span>
                    <span class="m-lbl">Total Students</span>
                </div>
            </div>
            <div class="metric-pill">
                <div class="m-icon">💺</div>
                <div class="m-body">
                    <span class="m-val">{total_capacity}</span>
                    <span class="m-lbl">Total Capacity</span>
                </div>
            </div>
            <div class="metric-pill">
                <div class="m-icon">{'✅' if total_capacity >= total_students else '❌'}</div>
                <div class="m-body">
                    <span class="m-val">{total_capacity - total_students}</span>
                    <span class="m-lbl">Spare Seats</span>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        if total_capacity < total_students:
            st.error("❌ Room capacity is insufficient. Please add more rooms or benches.")

        if st.button("⚡  Generate Seating Arrangement", disabled=total_capacity < total_students):
            with st.spinner("Allocating seats intelligently..."):
                students = st.session_state.students.copy()
                rooms = st.session_state.rooms

                branches = {}
                for student in students:
                    branch = student["Branch"]
                    if branch not in branches:
                        branches[branch] = []
                    branches[branch].append(student)

                for branch in branches:
                    branches[branch] = sorted(branches[branch], key=lambda x: x["Roll Number"])

                branch_names = list(branches.keys())
                branch_index = 0
                seating = []

                for room in rooms:
                    room_no = room["Room Number"]
                    benches_count = room["Benches"]
                    spb = room["Students Per Bench"]

                    for bench_no in range(1, benches_count + 1):
                        bench_data = {"Room Number": room_no, "Bench Number": bench_no}
                        students_added = 0

                        for seat_no in range(1, spb + 1):
                            found_student = False
                            for _ in range(len(branch_names)):
                                branch = branch_names[branch_index % len(branch_names)]
                                branch_index += 1
                                if branches[branch]:
                                    student = branches[branch].pop(0)
                                    bench_data[f"Seat {seat_no}"] = student["Roll Number"] + " - " + student["Name"]
                                    students_added += 1
                                    found_student = True
                                    break
                            if not found_student:
                                bench_data[f"Seat {seat_no}"] = "Empty"

                        if students_added == 0:
                            break
                        seating.append(bench_data)

                st.session_state.seating = seating
            st.success(f"✅ Seating arrangement generated — {len(seating)} benches allocated!")

        if "seating" in st.session_state and st.session_state.seating:
            # Table view
            st.markdown('<div class="card"><div class="card-title">📋 Seating Table</div>', unsafe_allow_html=True)
            st.table(st.session_state.seating)
            st.markdown("</div>", unsafe_allow_html=True)

            # Classroom layout
            

            # Excel download
            seating_df = pd.DataFrame(st.session_state.seating)
            if not seating_df.empty:
                output = BytesIO()
                with pd.ExcelWriter(output, engine="openpyxl") as writer:
                    room_numbers = seating_df["Room Number"].unique()
                    for room in room_numbers:
                        room_df = seating_df[seating_df["Room Number"] == room]
                        sheet_name = f"Room_{room}"
                        if "exam_details" in st.session_state:
                            details = st.session_state.exam_details
                            exam_info = pd.DataFrame([
                                ["Exam Name", details["Exam Name"]],
                                ["Subject", details["Subject"]],
                                ["Exam Date", details["Exam Date"]],
                                ["Exam Time", details["Exam Time"]],
                            ])
                            exam_info.to_excel(writer, sheet_name=sheet_name, startrow=0, index=False, header=False)
                            room_df.to_excel(writer, sheet_name=sheet_name, startrow=6, index=False)
                        else:
                            room_df.to_excel(writer, sheet_name=sheet_name, index=False)
                excel_data = output.getvalue()

                st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)
                st.download_button(
                    label="📥  Download Room-wise Excel",
                    data=excel_data,
                    file_name="room_wise_seating_arrangement.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )

            st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)
            if st.button("🗑️  Clear Seating Arrangement"):
                st.session_state.seating = []
                st.success("✅ Seating arrangement cleared.")

# ── SEARCH STUDENT ────────────────────────────────────────────────────────────
elif menu == "Search Student":
    st.markdown("""
    <div class="page-header">
        <div class="badge">Lookup</div>
        <h1>🔍 Search Student Seat</h1>
        <p>Find a student's exact room and bench by entering their roll number.</p>
    </div>
    """, unsafe_allow_html=True)

    if "seating" not in st.session_state or len(st.session_state.seating) == 0:
        st.warning("⚠️ Please generate the seating arrangement first.")
    else:
        st.markdown('<div class="card"><div class="card-title">🔎 Roll Number Lookup</div>', unsafe_allow_html=True)
        col1, col2 = st.columns([3, 1])
        with col1:
            search_roll = st.text_input("Enter Roll Number", placeholder="e.g. 4VV24CS042", label_visibility="collapsed")
        with col2:
            search_btn = st.button("🔍  Search")
        st.markdown("</div>", unsafe_allow_html=True)

        if search_btn and search_roll.strip():
            query = search_roll.strip().upper()
            found = False
            for row in st.session_state.seating:
                for seat in row:
                    if seat.startswith("Seat") and query in row[seat]:
                        st.markdown(f"""
                        <div class="search-result">
                            <h3>✅ Student Found</h3>
                            <div class="result-row">
                                <span class="result-key">Room Number</span>
                                <span class="result-val">{row['Room Number']}</span>
                            </div>
                            <div class="result-row">
                                <span class="result-key">Bench Number</span>
                                <span class="result-val">{row['Bench Number']}</span>
                            </div>
                            <div class="result-row">
                                <span class="result-key">Seat</span>
                                <span class="result-val">{seat}</span>
                            </div>
                            <div class="result-row">
                                <span class="result-key">Student</span>
                                <span class="result-val">{row[seat]}</span>
                            </div>
                        </div>
                        """, unsafe_allow_html=True)
                        found = True

            if not found:
                st.error(f"❌ No student with roll number **{query}** found in the seating arrangement.")