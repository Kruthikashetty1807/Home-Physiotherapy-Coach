
import streamlit as st
import base64
import time
import json
import streamlit.components.v1 as components

from streamlit_webrtc import webrtc_streamer
from video_processor import VideoProcessor
import backend


# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Home Physiotherapy Coach",
    page_icon="🏃",
    layout="wide"
)

backend.initialize_backend()

# ---------------- CUSTOM FRONTEND DESIGN ----------------

st.markdown("""
<style>

/* Main application background */
.stApp {
    background-color: #F5F8FC;
}

/* Main content */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1400px;
}

/* Main headings */
h1, h2, h3 {
    color: #183153;
    font-weight: 700;
}

/* Paragraph text */
p, label {
    color: #475569;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #102A43;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span {
    color: #FFFFFF;
}

/* Buttons */
.stButton > button,
.stFormSubmitButton > button,
[data-testid="stFormSubmitButton"] button {
    background-color: #2563EB !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 10px;
    padding: 0.65rem 1rem;
    font-size: 16px !important;
    font-weight: 700 !important;
    min-height: 45px;
}

/* Button text */
.stButton > button p,
.stFormSubmitButton > button p,
[data-testid="stFormSubmitButton"] button p {
    color: #FFFFFF !important;
    font-size: 16px !important;
    font-weight: 700 !important;
}

/* Hover effect */
.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background-color: #1D4ED8 !important;
    color: #FFFFFF !important;
}

/* Input fields */
.stTextInput input,
.stNumberInput input,
.stTextArea textarea {
    border-radius: 9px;
}

/* Select boxes */
.stSelectbox div[data-baseweb="select"] {
    border-radius: 9px;
}

/* Metric cards */
[data-testid="stMetric"] {
    background-color: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #E2E8F0;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
}

/* Dataframes */
[data-testid="stDataFrame"] {
    border-radius: 10px;
}

/* Containers */
[data-testid="stVerticalBlockBorderWrapper"] {
    border-radius: 12px;
}

/* Dividers */
hr {
    border-color: #E2E8F0;
}

/* Captions */
.stCaption {
    color: #64748B;
}
/* Project Objective Cards */
.objective-card {
    background: #FFFFFF;
    border: 1px solid #E2EAF2;
    border-radius: 14px;
    padding: 22px;
    margin-bottom: 16px;
    min-height: 145px;
    box-shadow: 0 3px 12px rgba(15, 42, 67, 0.04);
    transition: 0.2s ease;
}

.objective-card:hover {
    border-color: #60A5FA;
    box-shadow: 0 6px 18px rgba(37, 99, 235, 0.09);
    transform: translateY(-2px);
}

.objective-icon {
    font-size: 25px;
    margin-bottom: 10px;
}

.objective-title {
    color: #183153;
    font-size: 18px;
    font-weight: 700;
    margin-bottom: 8px;
}

.objective-description {
    color: #64748B;
    font-size: 14px;
    line-height: 1.6;
}

/* Key Feature Cards */
.feature-card {
    background: #FFFFFF;
    border: 1px solid #E2EAF2;
    border-radius: 14px;
    padding: 18px 14px;
    min-height: 175px;
    margin-bottom: 16px;
    box-shadow: 0 3px 12px rgba(15, 42, 67, 0.04);
    transition: 0.2s ease;
}

.feature-card:hover {
    border-color: #60A5FA;
    transform: translateY(-3px);
    box-shadow: 0 6px 18px rgba(37, 99, 235, 0.09);
}

.feature-icon {
    font-size: 28px;
    margin-bottom: 13px;
}

.feature-title {
    color: #183153;
    font-size: 16px;
    font-weight: 700;
    margin-bottom: 8px;
}

.feature-description {
    color: #64748B;
    font-size: 13px;
    line-height: 1.6;

/* Technology Stack Cards */
.technology-card {
    background: #FFFFFF;
    border: 1px solid #E2EAF2;
    border-radius: 14px;
    padding: 20px 12px;
    min-height: 145px;
    margin-bottom: 16px;
    text-align: center;
    box-shadow: 0 3px 12px rgba(15, 42, 67, 0.04);
    transition: 0.2s ease;
}

.technology-card:hover {
    border-color: #60A5FA;
    transform: translateY(-3px);
    box-shadow: 0 6px 18px rgba(37, 99, 235, 0.09);
}

.technology-icon {
    font-size: 30px;
    margin-bottom: 12px;
}

.technology-title {
    color: #183153;
    font-size: 17px;
    font-weight: 700;
    margin-bottom: 7px;
}

.technology-description {
    color: #64748B;
    font-size: 12px;
    line-height: 1.5;
}
/* Colorful right-side main application background */
[data-testid="stAppViewContainer"] {
    background: linear-gradient(
        135deg,
        #F0F6FF,
        #F7F1FF,
        #EEFAF5
    ) !important;
}

/* Keep sidebar muted navy blue */
[data-testid="stSidebar"] {
    background-color: #294967 !important;
}
/* Colorful metric cards on every page */
div[data-testid="stMetric"] {
    background: linear-gradient(135deg, #DCEBFF, #EDE2FF) !important;
    padding: 20px !important;
    border-radius: 16px !important;
    border: 1px solid #C8D8F5 !important;
    box-shadow: 0 3px 10px rgba(70, 90, 140, 0.08) !important;
}

/* Colorful bordered exercise and content boxes */
div[data-testid="stVerticalBlockBorderWrapper"] > div {
    background: linear-gradient(135deg, #E5F2FF, #FCEBFA) !important;
    border: 1px solid #D2DDF5 !important;
    border-radius: 16px !important;
}

/* Colorful buttons */
.stButton > button {
    background: linear-gradient(135deg, #D5E8FF, #E8D9FF) !important;
    color: #294967 !important;
    border: 1px solid #C5D5F0 !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
}

.stButton > button:hover {
    background: linear-gradient(135deg, #BFD9FF, #D9C5FF) !important;
}

.stButton > button:hover {
    background: linear-gradient(135deg, #C9DEFF, #E2CEFF) !important;
    border-color: #A9BCE8 !important;
}
/* Fix visibility of the hero heading */
.home-hero {
    padding-top: 35px !important;
    overflow: visible !important;
}

.hero-label {
    display: block !important;
    line-height: 1.6 !important;
    padding-top: 5px !important;
    margin-top: 0 !important;
    overflow: visible !important;
}

/* ===== PREMIUM HEALTHCARE APP DESIGN ===== */

/* Main application */
.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    background: #F7FAFF !important;
}

/* Main content spacing */
.block-container {
    max-width: 1500px !important;
    padding: 1.5rem 2rem 3rem 2rem !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #123653 0%, #0D2943 100%) !important;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #FFFFFF !important;
}


/* ===== PREMIUM SIDEBAR NAVIGATION ===== */

[data-testid="stSidebar"] [data-testid="stRadio"] > label {
    color: #FFFFFF !important;
    font-weight: 700;
    font-size: 18px;
    margin-bottom: 12px;
}

[data-testid="stSidebar"] [data-testid="stRadio"] div[role="radiogroup"] {
    gap: 9px;
}

[data-testid="stSidebar"] [data-testid="stRadio"] div[role="radiogroup"] label {
    background: transparent;
    border-radius: 14px;
    padding: 10px 13px;
    transition: background 0.2s ease;
}

[data-testid="stSidebar"] [data-testid="stRadio"] div[role="radiogroup"] label:hover {
    background: rgba(255,255,255,0.13);
}

[data-testid="stSidebar"] [data-testid="stRadio"] div[role="radiogroup"] label:has(input:checked) {
    background: linear-gradient(100deg, #2478BD, #438CC5);
    box-shadow: 0 4px 12px rgba(0,0,0,0.12);
}

[data-testid="stSidebar"] [data-testid="stRadio"] div[role="radiogroup"] label p {
    color: white !important;
    font-weight: 600;
}

/* Hero banner */
.home-hero {
    position: relative;
    overflow: hidden;
    background: linear-gradient(115deg, #EAF3FF 0%, #DCEBFF 55%, #C8E0FF 100%);
    border-radius: 24px;
    padding: 42px 38px;
    margin: 0 0 26px 0;
    min-height: 285px;
    box-shadow: 0 8px 28px rgba(36, 94, 160, 0.10);
}

.hero-label {
    display: inline-block;
    background: #D4E6FF;
    color: #1555A5;
    padding: 10px 18px;
    border-radius: 30px;
    font-size: 14px;
    font-weight: 700;
    letter-spacing: 0.5px;
    margin-bottom: 18px;
}

.home-hero h1 {
    color: #10264D !important;
    font-size: clamp(36px, 4vw, 58px);
    line-height: 1.08;
    font-weight: 800;
    margin: 0 0 18px 0;
}

.home-hero h1 br {
    display: block;
}

.home-hero p {
    color: #334D73 !important;
    font-size: 17px;
    line-height: 1.6;
    max-width: 750px;
}

.hero-tag {
    color: #1555A5;
    font-weight: 700;
    margin-top: 14px;
}

/* Section headings */
.section-heading {
    margin: 25px 0;
}

.section-heading h2 {
    color: #10264D !important;
    font-size: 28px;
    font-weight: 800;
}

.section-heading p {
    color: #526782 !important;
    font-size: 16px;
}

/* Cards */
.objective-card,
.feature-card,
.technology-card,
[data-testid="stVerticalBlockBorderWrapper"] {
    background: #FFFFFF;
    border: 1px solid #DFE9F7;
    border-radius: 18px;
    box-shadow: 0 5px 18px rgba(31, 75, 130, 0.06);
}

/* Buttons */
.stButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(100deg, #1769F5, #3296F5) !important;
    color: white !important;
    border: none !important;
    border-radius: 13px !important;
    font-weight: 700 !important;
    min-height: 46px;
    box-shadow: 0 4px 10px rgba(37, 99, 235, 0.18);
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background: #1457D9 !important;
    transform: translateY(-1px);
}

/* Form fields */
.stTextInput input,
.stNumberInput input,
.stTextArea textarea,
.stSelectbox div[data-baseweb="select"] {
    border-radius: 11px !important;
}

/* Colorful metric cards */
[data-testid="stMetric"] {
    background: linear-gradient(135deg, #DCEBFF, #EADFFF) !important;
    padding: 20px !important;
    border-radius: 16px !important;
    border: 1px solid #B8CCF0 !important;
    box-shadow: 0 3px 10px rgba(70, 90, 140, 0.12) !important;
}

/* Dividers */
hr {
    border-color: #DFE9F7 !important;
}

/* Mobile layout */
@media (max-width: 768px) {
    .block-container {
        padding: 1rem !important;
    }

    .home-hero {
        padding: 25px 20px;
    }

    .home-hero h1 {
        font-size: 36px;
    }
}

.sidebar-brand {
    display: flex;
    flex-direction: row;
    align-items: center;
    gap: 12px;
    width: 100%;
    padding: 18px 5px 25px 5px;
    margin-bottom: 18px;
    border-bottom: 1px solid rgba(255,255,255,0.2);
}

.brand-icon {
    font-size: 36px;
    background: rgba(255,255,255,0.12);
    border-radius: 15px;
    padding: 8px;
    min-width: 55px;
    text-align: center;
}

.sidebar-brand .brand-name,
.sidebar-brand .brand-name p {
    color: #FFFFFF !important;
    font-size: 16px !important;
    font-weight: 750 !important;
    line-height: 1.4;
    margin: 0;
}

.sidebar-brand .brand-name span {
    display: block;
    color: #55D5F0 !important;
    font-size: 19px;
    font-weight: 700;
}

/* ===== SIDEBAR BRAND DESIGN ===== */

.sidebar-brand {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 18px 5px 25px 5px;
    margin-bottom: 18px;
    border-bottom: 1px solid rgba(255,255,255,0.2);
}

.brand-icon {
    font-size: 42px;
    background: rgba(255,255,255,0.12);
    border-radius: 15px;
    padding: 8px;
    min-width: 65px;
    text-align: center;
}

.brand-name {
    color: #FFFFFF !important;
    font-size: 17px;
    font-weight: 750;
    line-height: 1.4;
}

.brand-name span {
    display: block;
    color: #55D5F0 !important;
    font-size: 19px;
    font-weight: 700;
}

/* HOME PAGE SECTION STYLING */

.home-welcome {
    background: linear-gradient(120deg, #E5F1FF, #F0EAFE);
    padding: 25px;
    border-radius: 18px;
    border-left: 5px solid #438CC5;
    margin-top: 20px;
    margin-bottom: 20px;
}

.home-welcome h2 {
    color: #173B5E !important;
    font-size: 25px !important;
}

.home-welcome p {
    color: #526B83 !important;
    font-size: 15px;
}

.home-section-title {
    color: #173B5E !important;
    font-size: 25px !important;
    font-weight: 750 !important;
    margin-bottom: 5px;
}

.home-section-subtitle {
    color: #718096 !important;
    font-size: 14px;
    margin-bottom: 18px;
}

.home-help-card {
    padding: 24px 18px;
    border-radius: 18px;
    min-height: 205px;
    box-shadow: 0 5px 18px rgba(40, 70, 100, 0.08);
    border: 1px solid rgba(40,70,100,0.08);
}

.home-help-card h3 {
    color: #173B5E !important;
    font-size: 18px !important;
}

.home-help-card p {
    color: #52677D !important;
    font-size: 14px;
}

.home-start-card {
    background: linear-gradient(120deg, #DCEEFF, #E8E5FF);
    padding: 30px;
    border-radius: 20px;
    border: 1px solid #D6E3FA;
    box-shadow: 0 6px 20px rgba(40,70,100,0.08);
}

.home-start-card h2 {
    color: #173B5E !important;
}

.home-start-card p {
    color: #52677D !important;
}

</style>
""", unsafe_allow_html=True)


EXERCISES = [
    "Squats",
    "Shoulder Raises",
    "Seated Knee Extensions",
    "Bicep Curls",
    "Arm Circles",
    "Wall Push-ups",
    "Standing Leg Raises",
    "Side Leg Raises",
    "Calf Raises",
    "Standing Knee Raises",
    "Marching in Place",
    "Heel Raises",
    "Hip Abduction",
    "Hamstring Curls",
    "Glute Bridges",
    "Lunges"
]


# ---------------- SESSION MANAGEMENT ----------------

def start_user_session(user, patient=None):

    st.session_state["user"] = user

    if patient is not None:
        st.session_state["patient_profile"] = patient
    else:
        st.session_state.pop("patient_profile", None)


# ---------------- AUTHENTICATION ----------------

def authentication_screen():

    st.title("🏃 Home Physiotherapy Exercise Coach")

    st.write(
        "Welcome! Login or create an account to continue."
    )

    role = st.radio(
        "Select Account Type",
        ["Physiotherapist", "Patient"],
        horizontal=True
    )

    tab1, tab2 = st.tabs(["Login", "Register"])

    # ---------------- LOGIN ----------------

    with tab1:

        with st.form("login_form"):

            email = st.text_input("Email Address")

            password = st.text_input(
                "Password",
                type="password"
            )

            submitted = st.form_submit_button(
                "Login",
                use_container_width=True
            )

            if submitted:

                user = backend.login_user(
                    email,
                    password
                )

                if user is None:

                    st.error("Invalid email or password.")

                elif user["role"] != role.lower():

                    st.error(
                        "This account belongs to a different portal."
                    )

                else:

                    if role == "Patient":

                        patient = backend.fetch_patient_by_user_id(
                            user["id"]
                        )

                        if patient is None:

                            st.error("Patient profile not found.")

                        else:

                            start_user_session(user, patient)
                            st.rerun()

                    else:

                        start_user_session(user)
                        st.rerun()

    # ---------------- REGISTRATION ----------------

    with tab2:

        with st.form("register_form"):

            name = st.text_input("Full Name")

            new_email = st.text_input("Email Address")

            new_password = st.text_input(
                "Create Password",
                type="password"
            )

            confirm_password = st.text_input(
                "Confirm Password",
                type="password"
            )

            age = None
            gender = None

            if role == "Patient":

                age = st.number_input(
                    "Age",
                    min_value=1,
                    max_value=120,
                    value=25
                )

                gender = st.selectbox(
                    "Gender",
                    ["Male", "Female", "Other"]
                )

            submitted = st.form_submit_button(
                "Create Account",
                use_container_width=True
            )

            if submitted:

                try:

                    if not name.strip():
                        raise ValueError("Enter your name.")

                    if not new_email.strip():
                        raise ValueError("Enter your email address.")

                    if new_password != confirm_password:
                        raise ValueError("Passwords do not match.")

                    if not new_password:
                        raise ValueError("Enter a password.")

                    if role == "Physiotherapist":

                        backend.register_physiotherapist(
                            name,
                            new_email,
                            new_password
                        )

                    else:

                        backend.register_patient_account(
                            name,
                            new_email,
                            new_password,
                            int(age),
                            gender
                        )

                    st.success(
                        "Account created successfully! Please log in."
                    )

                except ValueError as error:

                    st.error(str(error))

                except Exception as error:

                    st.error(
                        f"Registration failed: {error}"
                    )


# ---------------- AUTHENTICATION GATE ----------------

if "user" not in st.session_state:

    authentication_screen()
    st.stop()


current_user = st.session_state["user"]


# ---------------- SIDEBAR BRANDING ----------------

st.sidebar.markdown("""
<div style="display:flex; align-items:center; gap:12px; padding:18px 5px 25px 5px; margin-bottom:18px; border-bottom:1px solid rgba(255,255,255,0.2);">
    <div style="font-size:36px; background:rgba(255,255,255,0.12); border-radius:15px; padding:8px;">🧘</div>
    <div style="color:#FFFFFF; font-size:16px; font-weight:750; line-height:1.5;">
        Home Physiotherapy
        <span style="display:block; color:#55D5F0; font-size:19px; font-weight:700;">Coach</span>
    </div>
</div>
""", unsafe_allow_html=True)

# ---------------- LOGOUT ----------------

if st.sidebar.button("Logout"):

    st.session_state.pop("user", None)
    st.session_state.pop("patient_profile", None)

    st.rerun()

# ---------------- SIDEBAR ----------------

st.sidebar.title("Navigation")

st.sidebar.write(
    f'Logged in as: {current_user["name"]}'
)

st.sidebar.caption(
    f'Account type: {current_user["role"].title()}'
)


# ---------------- ROLE-BASED NAVIGATION ----------------

if current_user["role"] == "physiotherapist":

    menu_options = [
        "Home",
        "Dashboard",
        "Patient & Prescription",
        "Session History",
        "About"
    ]

else:

    menu_options = [
        "Home",
        "Dashboard",
        "Exercise Monitor",
        "Exercise Instructions",
        "Session History",
        "About"

    ]

def navigate_to(target_page):
    st.session_state["navigation"] = target_page


page = st.sidebar.radio(
    "Navigation",
    menu_options,
    key="navigation"
)


# ---------------- ROLE-BASED PATIENT ACCESS ----------------

if current_user["role"] == "physiotherapist":

    patients = backend.fetch_patients(
        current_user["id"]
    )

else:

    patient = backend.fetch_patient_by_user_id(
        current_user["id"]
    )

    if patient is None:

        st.error("Patient profile not found.")
        st.stop()

    patients = [patient]




# ---------------- HOME PAGE ----------------

if page == "Home":

    # ---------------- LOAD HERO IMAGE ----------------

    with open("assets/physiotherapy_hero.png", "rb") as image_file:
        hero_image_base64 = base64.b64encode(
            image_file.read()
        ).decode("utf-8")

    st.markdown(f"""
    <style>
    .home-hero {{
        background-image:
            linear-gradient(
                90deg,
                rgba(234,243,255,1) 0%,
                rgba(234,243,255,0.98) 45%,
                rgba(234,243,255,0.55) 68%,
                rgba(234,243,255,0.05) 100%
            ),
            url("data:image/png;base64,{hero_image_base64}");

        background-size: 100% 100%, auto 100%;
        background-position: center, right center;
        background-repeat: no-repeat;
        min-height: 330px;
        padding-right: 35%;
    }}
    </style>
    """, unsafe_allow_html=True)

    # ---------------- PROFESSIONAL HOME HERO ----------------

    st.markdown("""
    <div class="home-hero">
        <div class="hero-label">SMART HEALTHCARE • COMPUTER VISION</div>
        <h1>Home Physiotherapy<br>Exercise Coach</h1>
        <p>
            Supporting your recovery journey with intelligent
            movement monitoring, exercise tracking and real-time feedback.
        </p>
        <div class="hero-tag">AI-powered exercise monitoring</div>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    
    st.markdown("""
    <div class="home-welcome">
        <h2>Welcome to Smarter Home Physiotherapy 👋</h2>
        <p>
            Monitor your prescribed exercises, understand your movements
            and keep track of your exercise progress with intelligent
            exercise monitoring.
        </p>
    </div>
    """, unsafe_allow_html=True)



    st.divider()

    # ---------------- QUICK ACCESS ----------------

    
    
    # ---------------- QUICK ACCESS ----------------

    st.markdown("""
    <div class="section-heading">
        <h2>Quick Access</h2>
        <p>Explore the main areas of your physiotherapy application.</p>
    </div>
    """, unsafe_allow_html=True)

    quick_access = [
        ("📊", "Dashboard",
         "View exercise activity and progress.",
         "#E8F1FF", "Dashboard"),

        ("👥", "Patient Management",
         "Manage patient profiles and prescriptions.",
         "#E5F7F1", "Patient & Prescription"),

        ("📹", "Exercise Monitoring",
         "Monitor movements using your webcam.",
         "#FFF1E5", "Exercise Monitor"),

        ("📋", "Session History",
         "Review completed exercise sessions.",
         "#F1EAFE", "Session History")
    ]

    # Display only pages available to the logged-in role
    available_access = [
        item for item in quick_access if item[4] in menu_options
    ]

    access_columns = st.columns(len(available_access))

    for index, (icon, heading, description, color, target) in enumerate(available_access):

        with access_columns[index]:

            st.markdown(f"""
            <div style="
                background: {color};
                padding: 20px 15px;
                border-radius: 16px;
                min-height: 155px;
                border: 1px solid rgba(40,70,100,0.10);
                box-shadow: 0 4px 12px rgba(30,60,90,0.07);
            ">
                <div style="font-size: 32px;">{icon}</div>
                <div style="
                    font-size: 17px;
                    font-weight: 700;
                    color: #183653;
                    margin-top: 12px;
                ">{heading}</div>
                <div style="
                    font-size: 13px;
                    color: #52677D;
                    margin-top: 8px;
                ">{description}</div>
            </div>
            """, unsafe_allow_html=True)

            st.button(
                "Open →",
                key=f"quick_access_{target}",
                on_click=navigate_to,
                args=(target,),
                use_container_width=True
            )


    # ---------------- HOW THIS APPLICATION HELPS ----------------

    # ---------------- HOW THIS APPLICATION HELPS ----------------

    st.markdown("""
    <div class="section-heading">
        <h2>How This Application Helps</h2>
        <p>Supporting patients throughout their home exercise journey.</p>
    </div>
    """, unsafe_allow_html=True)

    help_items = [
        ("🎯", "Movement Monitoring",
         "Observe body movements and analyze joint angles."),
        ("💬", "Real-Time Feedback",
         "Receive movement guidance and repetition feedback."),
        ("📈", "Progress Tracking",
         "Maintain session records and review exercise progress.")
    ]

    help_colors = ["#E5F7F1", "#FFF1E5", "#E8F1FF"]

    help_columns = st.columns(3)

    for index, (icon, heading, description) in enumerate(help_items):
        with help_columns[index]:
            st.markdown(f"""
            <div class="home-help-card"
                 style="background:{help_colors[index]};">
                <div style="font-size:36px;">{icon}</div>
                <h3>{heading}</h3>
                <p>{description}</p>
            </div>
            """, unsafe_allow_html=True)

    st.divider()

    # ---------------- GET STARTED ----------------

    st.markdown("""
    <div class="section-heading">
        <h2>Your Recovery Journey Starts Here</h2>
        <p>Exercise regularly and follow your physiotherapist's guidance.</p>
    </div>
    """, unsafe_allow_html=True)

    with st.container(border=True):
        st.markdown("### 🧘 Exercise with Confidence")

        st.write(
            "Select your prescribed exercises, position yourself in front "
            "of the webcam and follow the feedback provided by the application."
        )

        st.info(
            "Always follow your physiotherapist's instructions "
            "while performing exercises."
        )


# ---------------- ABOUT PAGE ----------------

elif page == "About":

    st.markdown("""
    <div class="section-heading">
        <h2>About Our Project</h2>
        <p>Understanding the purpose behind our Home Physiotherapy Exercise Coach.</p>
    </div>
    """, unsafe_allow_html=True)

    
    with st.container(border=True):

        st.markdown("### Project Overview")

        st.write(
            "Home Physiotherapy Exercise Coach is a webcam-based exercise "
            "monitoring application designed to support patients while "
            "performing physiotherapy exercises at home."
        )

        st.write(
            "It uses computer vision and pose detection to monitor body "
            "movements, calculate joint angles, count repetitions and "
            "provide real-time feedback."
        )


    st.markdown("### How Does It Work?")

    steps = [
        ("01", "Patient Selection", "Select the patient and prescribed exercise."),
        ("02", "Webcam Monitoring", "Use the webcam to capture exercise movements."),
        ("03", "Pose Detection", "MediaPipe detects body landmarks."),
        ("04", "Movement Analysis", "Calculate joint angles and count repetitions."),
        ("05", "Feedback & History", "Display feedback and save completed sessions.")
    ]

    for number, heading, description in steps:

        st.markdown(f"""
        <div class="objective-card">
            <div class="objective-title">{number} — {heading}</div>
            <div class="objective-description">{description}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("### Project Limitations")

    st.divider()

    # ---------------- WHY THIS PROJECT ----------------

    st.markdown("""
    <div class="section-heading">
        <h2>Why This Project?</h2>
        <p>Making home physiotherapy exercise monitoring easier and smarter.</p>
    </div>
    """, unsafe_allow_html=True)

    st.write(
        """
        Patients often need to perform physiotherapy exercises at home.
        However, they may find it difficult to remember the correct
        movements, maintain proper posture and track their progress
        without continuous supervision.

        This application helps address these difficulties through
        webcam-based exercise monitoring and feedback.
        """
    )

    st.divider()

    # ---------------- PROJECT OBJECTIVES ----------------

    st.markdown("""
    <div class="section-heading">
        <h2>Our Project Objectives</h2>
        <p>Technology that supports safer and smarter exercise monitoring.</p>
    </div>
    """, unsafe_allow_html=True)

    objectives = [
        ("👤", "Patient Management", "Manage patient profiles and maintain exercise records."),
        ("📐", "Joint Angle Detection", "Detect body landmarks and calculate joint angles using MediaPipe."),
        ("🔢", "Repetition Counting", "Count repetitions based on detected exercise movements."),
        ("📋", "Exercise Prescriptions", "Allow physiotherapists to prescribe exercises, sets and repetitions."),
        ("💬", "Real-Time Feedback", "Provide visual and voice feedback during exercise sessions."),
        ("📊", "Progress Tracking", "Store completed sessions and monitor exercise history.")
    ]

    objective_columns = st.columns(2)

    for index, (icon, heading, description) in enumerate(objectives):
        with objective_columns[index % 2]:
            st.markdown(f"""
            <div class="objective-card">
                <div class="objective-icon">{icon}</div>
                <div class="objective-title">{heading}</div>
                <div class="objective-description">{description}</div>
            </div>
            """, unsafe_allow_html=True)

    st.divider()

    # ---------------- KEY FEATURES ----------------

    st.markdown("""
    <div class="section-heading">
        <h2>Powerful Features</h2>
        <p>Everything you need for intelligent home exercise monitoring.</p>
    </div>
    """, unsafe_allow_html=True)

    feature_data = [
        ("🔐", "Secure Login", "Separate access for patients and physiotherapists."),
        ("👥", "Patient Management", "Manage patient profiles and prescriptions."),
        ("📹", "Live Webcam Monitoring", "Monitor exercise movements through your webcam."),
        ("🦴", "Pose Detection", "Visualize body landmarks using MediaPipe."),
        ("📐", "Joint Angle Analysis", "Calculate joint angles during movements."),
        ("🔢", "Rep Counter", "Track completed exercise repetitions."),
        ("🔊", "Voice Feedback", "Receive spoken feedback during exercise."),
        ("📈", "Session History", "Review previously completed exercise sessions.")
    ]

    feature_columns = st.columns(4)

    for index, (icon, title, description) in enumerate(feature_data):
        with feature_columns[index % 4]:
            st.markdown(f"""
            <div class="feature-card">
                <div class="feature-icon">{icon}</div>
                <div class="feature-title">{title}</div>
                <div class="feature-description">{description}</div>
            </div>
            """, unsafe_allow_html=True)

    st.divider()

    # ---------------- TECHNOLOGY STACK ----------------

    st.markdown("""
    <div class="section-heading">
        <h2>Technology Behind the Project</h2>
        <p>Tools and frameworks used to build our physiotherapy application.</p>
    </div>
    """, unsafe_allow_html=True)

    technologies = [
        ("🐍", "Python", "Core Programming Language"),
        ("👁️", "OpenCV", "Computer Vision"),
        ("🦴", "MediaPipe", "Pose Detection"),
        ("🌐", "Streamlit", "Frontend Framework"),
        ("🗄️", "SQLite", "Database Management"),
        ("🔢", "NumPy", "Numerical Computing"),
        ("📷", "WebRTC", "Live Webcam Streaming")
    ]

    tech_columns = st.columns(4)

    for index, (icon, name, description) in enumerate(technologies):
        with tech_columns[index % 4]:
            st.markdown(f"""
            <div class="technology-card">
                <div class="technology-icon">{icon}</div>
                <div class="technology-title">{name}</div>
                <div class="technology-description">{description}</div>
            </div>
            """, unsafe_allow_html=True)

    st.divider()



    st.warning("""
    - Exercise monitoring depends on webcam visibility and lighting.
    - Pose detection may not always identify movements accurately.
    - Angle thresholds are demonstration values, not clinically validated.
    - This application does not replace professional physiotherapy advice.
    """)

    st.caption(
        "Developed as an educational project using Python, OpenCV, "
        "MediaPipe, Streamlit and SQLite."
    )


# ---------------- DASHBOARD ----------------

elif page == "Dashboard":

    st.markdown("""
    <div class="section-heading">
        <h2>Welcome to Your Dashboard</h2>
        <p>Your physiotherapy activity and progress at a glance.</p>
    </div>
    """, unsafe_allow_html=True)

    total_sessions = 0
    total_reps = 0

    for patient in patients:

        sessions = backend.fetch_session_history(
            patient["id"]
        )

        total_sessions += len(sessions)

        for session in sessions:
            total_reps += session["completed_reps"]

    if current_user["role"] == "physiotherapist":

        st.subheader("Physiotherapist Overview")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Patients",
            len(patients),
            help="Number of patients managed by you."
        )

        col2.metric(
            "Completed Repetitions",
            total_reps
        )

        col3.metric(
            "Total Sessions",
            total_sessions
        )

        st.markdown("### Patient Management")

        st.info(
            "Use the Patient & Prescription page to manage "
            "patient profiles and create exercise prescriptions."
        )

    else:

        st.subheader("Patient Overview")

        patient_id = patients[0]["id"]

        prescriptions = backend.fetch_active_prescriptions(
            patient_id
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Prescribed Exercises",
            len(prescriptions)
        )

        col2.metric(
            "Completed Repetitions",
            total_reps
        )

        col3.metric(
            "Total Sessions",
            total_sessions
        )

        st.divider()

      
        st.subheader("My Prescribed Exercises")

        if prescriptions:

            # Create exercise selection list
            prescription_options = {
                f'{p["exercise"]} (Prescription ID: {p["id"]})': p
                for p in prescriptions
            }

            selected_exercise = st.selectbox(
                "Select an Exercise to View",
                list(prescription_options.keys()),
                key="patient_selected_prescription"
            )

            prescription = prescription_options[selected_exercise]

            with st.container(border=True):

                st.markdown(
                    f"### {prescription['exercise']}"
                )

                sets = prescription.get("sets") or 1
                reps = prescription["target_reps"]
                total_target = sets * reps

                col1, col2, col3 = st.columns(3)

                col1.metric("Sets", sets)
                col2.metric("Reps per Set", reps)
                col3.metric("Total Target", total_target)

                st.markdown("**Target Angle Range**")

                if prescription["min_angle"] is not None:

                    st.write(
                        f"{prescription['min_angle']}° "
                        f"to {prescription['max_angle']}°"
                    )

                else:

                    st.write("Not specified")

                st.markdown("**Instructions**")

                st.write(
                    prescription.get("instructions")
                    or "No instructions provided."
                )

        else:

            st.info(
                "Your physiotherapist has not prescribed "
                "any active exercises yet."
            )

        st.divider()

        st.markdown("### Keep Going!")

        st.write(
            "Follow your prescribed exercises and monitor "
            "your progress through your session history."
        )
  

# ---------------- PATIENT MANAGEMENT ----------------

elif page == "Patient & Prescription":

    st.markdown("""
    <div class="section-heading">
        <h2>Patient Management</h2>
        <p>Manage patient profiles, connect accounts and create personalized exercise prescriptions.</p>
    </div>
    """, unsafe_allow_html=True)

    # ---------------- LINK EXISTING PATIENT ----------------

    with st.container(border=True):

        st.subheader("🔗 Link Existing Patient Account")

        st.write(
            "Connect a patient who has already registered "
            "for a patient account."
        )

        try:

            available_accounts = backend.fetch_available_patient_accounts(
                current_user["id"]
            )

            if available_accounts:

                account_options = {
                    f'{p["name"]} - {p["email"]}': p
                    for p in available_accounts
                }

                with st.form("link_patient_form"):

                    selected_account = st.selectbox(
                        "Select Patient Account",
                        list(account_options.keys())
                    )

                    link_submitted = st.form_submit_button(
                        "Link Patient Account"
                    )

                    if link_submitted:

                        selected_patient = account_options[
                            selected_account
                        ]

                        try:

                            backend.link_existing_patient(
                                selected_patient["user_id"],
                                current_user["id"]
                            )

                            st.success(
                                f'{selected_patient["name"]} '
                                "has been linked successfully!"
                            )

                            st.rerun()

                        except ValueError as error:
                            st.error(str(error))

                        except Exception as error:
                            st.error(f"Unable to link patient: {error}")

            else:

                st.info(
                    "No available patient accounts found. "
                    "The patient may already be linked to another "
                    "physiotherapist."
                )

        except Exception as error:

            st.error(f"Unable to load patient accounts: {error}")

    st.write("")

    # ---------------- REGISTER NEW PATIENT ----------------

    with st.expander("➕ Register New Patient"):

        st.warning(
            "This creates a patient profile without a login account. "
            "If the patient already has an account, use the linking "
            "section above instead."
        )

        with st.form("patient_form"):

            name = st.text_input("Patient Name")

            age = st.number_input(
                "Age",
                min_value=1,
                max_value=120,
                value=25
            )

            gender = st.selectbox(
                "Gender",
                ["Male", "Female", "Other"]
            )

            submitted = st.form_submit_button("Register Patient")

            if submitted:

                if name.strip():

                    try:

                        patient_id = backend.register_patient(
                            name.strip(),
                            int(age),
                            gender,
                            current_user["id"]
                        )

                        st.success(
                            f"Patient registered! ID: {patient_id}"
                        )

                        st.rerun()

                    except Exception as error:

                        st.error(
                            f"Unable to register patient: {error}"
                        )

                else:

                    st.error("Enter patient name.")

    # ---------------- PATIENT LIST ----------------

    patients = backend.fetch_patients(
        current_user["id"]
    )

    st.divider()

    st.subheader("👥 My Registered Patients")

    if patients:

        col1, col2 = st.columns(2)

        col1.metric("Total Patients", len(patients))

        linked_count = sum(
            1 for p in patients if p["user_id"] is not None
        )

        col2.metric("Linked Accounts", linked_count)

        patient_display = [
            {
                "Patient ID": p["id"],
                "Name": p["name"],
                "Age": p["age"],
                "Gender": p["gender"],
                "Login Account Linked": (
                    "Yes" if p["user_id"] is not None else "No"
                )
            }
            for p in patients
        ]

        st.dataframe(
            patient_display,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info(
            "You have not registered or linked any patients yet."
        )

    st.divider()

    # ---------------- CREATE PRESCRIPTION ----------------

    st.markdown("""
    <div class="section-heading">
        <h2>Create Exercise Prescription</h2>
        <p>Assign exercises, sets, repetitions and movement targets to patients.</p>
    </div>
    """, unsafe_allow_html=True)

    if patients:

        patient_options = {
            f'{p["name"]} (ID: {p["id"]})': p["id"]
            for p in patients
        }

        set_angle_range = st.checkbox(
            "Set target joint-angle range",
            key=f"enable_angle_range_{current_user['id']}"
        )

        with st.form("prescription_form"):

            selected_patient = st.selectbox(
                "Select Patient",
                list(patient_options.keys())
            )

            selected_exercises = st.multiselect(
    "Select Exercises",
    EXERCISES,
    placeholder="Choose two or more exercises"
)

            st.markdown("#### Exercise Target")

            col1, col2 = st.columns(2)

            with col1:

                sets = st.number_input(
                    "Number of Sets",
                    min_value=1,
                    max_value=20,
                    value=3,
                    step=1
                )

            with col2:

                target_reps = st.number_input(
    "Repetitions per Set",
    min_value=1,
    max_value=100,
    value=8,
    step=1
)

            total_reps = int(sets) * int(target_reps)

            st.info(
                f"Total Target: {int(sets)} sets × "
                f"{int(target_reps)} reps = {total_reps} reps"
            )

            st.markdown("#### Joint Angle Settings")

            min_angle = None
            max_angle = None

            if set_angle_range:

                col1, col2 = st.columns(2)

                with col1:

                    min_angle = st.number_input(
                        "Minimum Angle (degrees)",
                        min_value=0,
                        max_value=180,
                        value=0,
                        key=f"prescription_min_{current_user['id']}"
                    )

                with col2:

                    max_angle = st.number_input(
                        "Maximum Angle (degrees)",
                        min_value=0,
                        max_value=180,
                        value=180,
                        key=f"prescription_max_{current_user['id']}"
                    )

            instructions = st.text_area(
                "Exercise Instructions",
                placeholder="Enter exercise instructions for the patient..."
            )

            submitted = st.form_submit_button(
                "Create Prescription"
            )

            if submitted:

                patient_id = patient_options[selected_patient]

                if (
                    set_angle_range
                    and min_angle >= max_angle
                ):

                    st.error(
                        "Maximum angle must be greater than minimum angle."
                    )

                
                else:

                    try:

                        if not selected_exercises:

                            st.error("Please select at least one exercise.")

                        else:

                            created_count = 0

                            for exercise in selected_exercises:

                                prescription_id = backend.create_prescription(
                                    patient_id,
                                    exercise,
                                    int(target_reps),
                                    instructions,
                                    current_user["id"],
                                    min_angle,
                                    max_angle,
                                    sets=int(sets)
                                )

                                created_count += 1

                            st.success(
                                f"{created_count} exercise prescription(s) created successfully!"
                            )

                            st.success(
                                f"Each exercise: {int(sets)} sets × "
                                f"{int(target_reps)} reps = {total_reps} total reps."
                            )

                            st.rerun()

                    except ValueError as error:

                        st.error(str(error))

                    except Exception as error:

                        st.error(
                            f"Unable to create prescription: {error}"
                        )


    else:

        st.warning("Register or link a patient first.")


    # ---------------- ACTIVE PRESCRIPTIONS ----------------

    st.divider()

    st.markdown("""
    <div class="section-heading">
        <h2>Active Prescriptions</h2>
        <p>Select a prescription to view and update its details.</p>
    </div>
    """, unsafe_allow_html=True)

    try:

        active_prescriptions = backend.fetch_active_prescriptions_by_physiotherapist(
            current_user["id"]
        )

        if active_prescriptions:

            prescription_options = {
                f'{p["patient_name"]} - {p["exercise"]} (ID: {p["id"]})': p
                for p in active_prescriptions
            }

            st.metric(
                "Total Active Prescriptions",
                len(active_prescriptions)
            )

            selected_label = st.selectbox(
                "Select Prescription",
                list(prescription_options.keys()),
                key="selected_active_prescription"
            )

            prescription = prescription_options[selected_label]
            prescription_id = prescription["id"]

            with st.container(border=True):

                st.subheader(
                    f'{prescription["patient_name"]} - '
                    f'{prescription["exercise"]}'
                )

                st.write(f'**Sets:** {prescription["sets"]}')
                st.write(
                    f'**Repetitions per Set:** {prescription["target_reps"]}'
                )

                st.write(
                    f'**Instructions:** '
                    f'{prescription.get("instructions") or "No instructions"}'
                )

                edit_angle = st.checkbox(
                    "Edit joint-angle range",
                    value=(
                        prescription.get("min_angle") is not None
                        or prescription.get("max_angle") is not None
                    ),
                    key=f"edit_angle_{prescription_id}"
                )

                exercise_options = list(EXERCISES)

                if prescription["exercise"] not in exercise_options:
                    exercise_options.append(prescription["exercise"])

                with st.form(f"edit_prescription_{prescription_id}"):

                    selected_exercise = st.selectbox(
                        "Exercise",
                        exercise_options,
                        index=exercise_options.index(
                            prescription["exercise"]
                        )
                    )

                    col1, col2 = st.columns(2)

                    with col1:
                        updated_sets = st.number_input(
                            "Number of Sets",
                            min_value=1,
                            max_value=20,
                            value=int(prescription.get("sets") or 1)
                        )

                    with col2:
                        updated_reps = st.number_input(
                            "Repetitions per Set",
                            min_value=1,
                            max_value=100,
                            value=int(prescription.get("target_reps") or 1)
                        )

                    updated_min_angle = None
                    updated_max_angle = None

                    if edit_angle:

                        col1, col2 = st.columns(2)

                        with col1:
                            updated_min_angle = st.number_input(
                                "Minimum Angle",
                                min_value=0,
                                max_value=180,
                                value=int(prescription.get("min_angle") or 0)
                            )

                        with col2:
                            updated_max_angle = st.number_input(
                                "Maximum Angle",
                                min_value=0,
                                max_value=180,
                                value=int(
                                    prescription.get("max_angle")
                                    if prescription.get("max_angle") is not None
                                    else 180
                                )
                            )

                    updated_instructions = st.text_area(
                        "Exercise Instructions",
                        value=prescription.get("instructions") or ""
                    )

                    update_submitted = st.form_submit_button(
                        "Save Updated Prescription"
                    )

                    if update_submitted:

                        if (
                            edit_angle
                            and updated_min_angle >= updated_max_angle
                        ):
                            st.error(
                                "Maximum angle must be greater than minimum angle."
                            )

                        else:

                            try:

                                backend.update_prescription(
                                    prescription_id,
                                    current_user["id"],
                                    selected_exercise,
                                    int(updated_sets),
                                    int(updated_reps),
                                    updated_instructions,
                                    updated_min_angle,
                                    updated_max_angle
                                )

                                st.success(
                                    "Prescription updated successfully!"
                                )

                                st.rerun()

                            except Exception as error:
                                st.error(
                                    f"Unable to update prescription: {error}"
                                )

        else:

            st.info("No active prescriptions found.")

    except Exception as error:

        st.error(
            f"Unable to load active prescriptions: {error}"
        )


# ---------------- EXERCISE MONITOR ----------------

elif page == "Exercise Monitor":

    st.markdown("""
    <div class="section-heading">
        <h2>Live Exercise Coach</h2>
        <p>Perform your prescribed exercises with real-time movement monitoring and feedback.</p>
    </div>
    """, unsafe_allow_html=True)

    if not patients:

        st.warning("Patient profile not found.")

    else:

        patient = patients[0]
        patient_id = patient["id"]

        prescriptions = backend.fetch_active_prescriptions(
            patient_id
        )

        if not prescriptions:

            st.warning(
                "No active exercises prescribed by your physiotherapist."
            )

        else:

            st.markdown("### 1. Select Your Exercise")

            prescription_options = {}

            for p in prescriptions:

                sets = p.get("sets") or 1
                reps = p["target_reps"]

                label = (
                    f'{p["exercise"]} - '
                    f'{sets} Sets × {reps} Reps '
                    f'(ID: {p["id"]})'
                )

                prescription_options[label] = p

            selected_exercise = st.selectbox(
                "Choose an exercise",
                list(prescription_options.keys())
            )

            prescription = prescription_options[
                selected_exercise
            ]

            exercise = prescription["exercise"]

            sets = prescription.get("sets") or 1
            reps_per_set = prescription["target_reps"]
            total_target_reps = sets * reps_per_set

            st.success(f"Selected Exercise: {exercise}")

            st.divider()

            # ---------------- PRESCRIPTION DETAILS ----------------

            st.markdown("### 2. Your Exercise Prescription")

            col1, col2, col3 = st.columns(3)

            col1.metric("Number of Sets", sets)
            col2.metric("Reps per Set", reps_per_set)
            col3.metric("Total Target", total_target_reps)

            with st.container(border=True):

                st.markdown("**Joint Angle Settings**")

                if prescription["min_angle"] is not None:

                    col1, col2 = st.columns(2)

                    col1.metric(
                        "Minimum Angle",
                        f'{prescription["min_angle"]}°'
                    )

                    col2.metric(
                        "Maximum Angle",
                        f'{prescription["max_angle"]}°'
                    )

                else:

                    st.info("No target angle range was specified.")

                st.markdown("**Exercise Instructions**")

                st.write(prescription["instructions"])

            # ---------------- MONITOR STATE ----------------

            monitor_key = (
                f'{patient_id}_{prescription["id"]}'
            )

            state_key = f"monitor_{monitor_key}"

            if state_key not in st.session_state:

                st.session_state[state_key] = {
                    "reps": 0,
                    "angle": None,
                    "feedback": "Waiting for camera",
                    "state": "START"
                }

            shared_state = st.session_state[state_key]

            timer_key = f"timer_{monitor_key}"

            if timer_key not in st.session_state:

                st.session_state[timer_key] = None

            st.divider()

            # ---------------- LIVE WEBCAM ----------------

            st.markdown("### 3. Live Exercise Monitoring")

            st.info(
                "Allow camera access when your browser requests permission. "
                "Position your body clearly in front of the camera."
            )

            ctx = webrtc_streamer(
                key=f"physio_{monitor_key}",

                video_processor_factory=lambda: VideoProcessor(
                    exercise,
                    shared_state,
                    min_angle=prescription["min_angle"],
                    max_angle=prescription["max_angle"]
                ),

                media_stream_constraints={
                    "video": True,
                    "audio": False
                },

                async_processing=True
            )

            if ctx.state.playing:

                if st.session_state[timer_key] is None:

                    st.session_state[timer_key] = time.time()

            st.divider()

            # ---------------- LIVE STATISTICS ----------------

            st.markdown("### 4. Live Performance")

            @st.fragment(run_every=1)
            def display_live_stats():

                col1, col2 = st.columns(2)

                col1.metric(
                    "Completed Repetitions",
                    shared_state.get("reps", 0)
                )

                angle = shared_state.get("angle")

                col2.metric(
                    "Joint Angle",
                    f"{angle:.1f}°"
                    if angle is not None else "N/A"
                )

                current_feedback = shared_state.get(
                    "feedback",
                    "Waiting for camera"
                )

                st.info("Feedback: " + current_feedback)

                st.write(
                    "**Exercise State:**",
                    shared_state.get("state", "START")
                )

                st.divider()

                # ---------------- VOICE FEEDBACK ----------------

                st.markdown("### 5. Voice Feedback")

                voice_enabled = st.toggle(
                    "Enable Voice Feedback",
                    value=True,
                    key=f"voice_{monitor_key}"
                )

                speak_now = st.button(
                    "🔊 Speak Current Feedback",
                    key=f"speak_{monitor_key}"
                )

                if voice_enabled:

                    voice_html = f"""
                    <script>
                        const feedback = {json.dumps(current_feedback)};
                        const speakNow = {str(speak_now).lower()};
                        const storageKey = "physio_last_feedback_{monitor_key}";

                        const lastFeedback = localStorage.getItem(storageKey);

                        if (speakNow || feedback !== lastFeedback) {{

                            if ("speechSynthesis" in window) {{

                                window.speechSynthesis.cancel();

                                const message = new SpeechSynthesisUtterance(feedback);

                                message.lang = "en-IN";
                                message.rate = 1;
                                message.pitch = 1;

                                window.speechSynthesis.speak(message);

                                localStorage.setItem(storageKey, feedback);
                            }}
                        }}
                    </script>
                    """

                    components.html(
                        voice_html,
                        height=0
                    )

            display_live_stats()

            st.caption(
                "The webcam counts total repetitions across the prescription. "
                "It does not yet automatically separate individual sets. "
                "Follow your physiotherapist's instructions."
            )

            st.divider()

            # ---------------- SAVE SESSION ----------------

            st.markdown("### 6. Save Exercise Session")

            if st.button(
                "Save Completed Session",
                key=f"save_{monitor_key}"
            ):

                if ctx.state.playing:

                    st.warning(
                        "Stop the webcam before saving."
                    )

                elif shared_state.get("reps", 0) <= 0:

                    st.warning(
                        "Complete at least one repetition first."
                    )

                else:

                    start_time = st.session_state[timer_key]

                    duration = (
                        int(time.time() - start_time)
                        if start_time is not None else 0
                    )

                    backend.complete_session(
                        patient_id,
                        prescription["id"],
                        exercise,
                        shared_state["reps"],
                        total_target_reps,
                        duration
                    )

                    st.success(
                        "Exercise session saved successfully!"
                    )

                    shared_state.update({
                        "reps": 0,
                        "angle": None,
                        "feedback": "Session saved",
                        "state": "START"
                    })

                    st.session_state[timer_key] = None

                    st.rerun()




# ---------------- EXERCISE INSTRUCTIONS ----------------

elif page == "Exercise Instructions":

    st.markdown("""
    <div class="section-heading">
        <h2>My Prescribed Exercise Instructions</h2>
        <p>Follow the exercises and guidance provided by your physiotherapist.</p>
    </div>
    """, unsafe_allow_html=True)

    if not patients:

        st.warning("Patient profile not found.")

    else:

        patient_id = patients[0]["id"]

        prescriptions = backend.fetch_active_prescriptions(
            patient_id
        )

        if prescriptions:

            st.success(
                f"You have {len(prescriptions)} prescribed exercise(s)."
            )

            for index, prescription in enumerate(prescriptions, start=1):

                with st.container(border=True):

                    st.markdown(
                        f"### {index}. {prescription['exercise']}"
                    )

                    sets = prescription.get("sets") or 1
                    reps = prescription["target_reps"]

                    col1, col2 = st.columns(2)

                    col1.metric("Sets", sets)
                    col2.metric("Reps per Set", reps)

                    st.markdown("**Target Joint Angle**")

                    if prescription["min_angle"] is not None:

                        st.write(
                            f"{prescription['min_angle']}° to "
                            f"{prescription['max_angle']}°"
                        )

                    else:

                        st.write("Not specified")

                    st.markdown("**Instructions from your Physiotherapist**")

                    st.write(
                        prescription["instructions"]
                        or "Please follow your physiotherapist's verbal guidance."
                    )

        else:

            st.info(
                "No exercises prescribed yet. "
                "Please contact your physiotherapist."
            )

    st.warning(
        "Perform exercises according to your physiotherapist's guidance. "
        "Stop if you experience pain or discomfort."
    )

# ---------------- SESSION HISTORY ----------------


elif page == "Session History":

    st.header("Exercise Session History")

    if patients:

        if current_user["role"] == "physiotherapist":

            patient_options = {
                f'{p["name"]} (ID: {p["id"]})': p["id"]
                for p in patients
            }

            selected_patient = st.selectbox(
                "Select Patient",
                list(patient_options.keys())
            )

            patient_id = patient_options[selected_patient]

        else:

            patient_id = patients[0]["id"]

            st.write(
                "Viewing your personal exercise history."
            )

        sessions = backend.fetch_session_history(
            patient_id
        )

        if sessions:

            st.dataframe(
                sessions,
                use_container_width=True
            )

        else:

            st.info(
                "No exercise sessions recorded yet."
            )

    else:

        st.info(
            "No patients registered yet."
        )
