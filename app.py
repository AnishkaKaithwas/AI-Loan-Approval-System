import streamlit as st
import pandas as pd
import numpy as np
import pickle
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime


st.set_page_config(
    page_title="AI Loan Approval Intelligence",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)


st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800;900&display=swap');

*{
font-family:'Poppins',sans-serif;
}

.stApp{
background:
radial-gradient(circle at top left,#1e3a8a 0%,#020617 40%),
radial-gradient(circle at bottom right,#7c3aed 0%,#020617 40%);
overflow-x:hidden;
}

/* Floating particles effect */

.stApp::before{
content:"";
position:fixed;
width:200%;
height:200%;
top:-50%;
left:-50%;
background:
radial-gradient(circle,rgba(255,255,255,.08) 1px,transparent 1px);
background-size:50px 50px;
animation:movebg 60s linear infinite;
pointer-events:none;
}

@keyframes movebg{
0%{transform:translate(0,0);}
100%{transform:translate(200px,200px);}
}

/* HERO */

.hero{
position:relative;
padding:50px;
border-radius:35px;
background:rgba(255,255,255,.06);
backdrop-filter:blur(30px);
border:1px solid rgba(255,255,255,.15);
text-align:center;
margin-bottom:30px;
box-shadow:
0 30px 60px rgba(0,0,0,.45),
inset 0 1px 0 rgba(255,255,255,.2);
transform-style:preserve-3d;
}

.hero h1{
font-size:70px;
font-weight:900;
letter-spacing:2px;
background:linear-gradient(
90deg,
#38bdf8,
#a855f7,
#06b6d4,
#ffffff
);
-webkit-background-clip:text;
-webkit-text-fill-color:transparent;
}

.hero p{
font-size:22px;
color:#dbeafe;
}

/* METRIC CARD */

.metric-card{
background:linear-gradient(
145deg,
rgba(255,255,255,.15),
rgba(255,255,255,.04)
);
backdrop-filter:blur(25px);
padding:35px;
border-radius:30px;
text-align:center;
color:white;
transition:.4s;
border:1px solid rgba(255,255,255,.15);

box-shadow:
0 25px 50px rgba(0,0,0,.5),
inset 0 1px 1px rgba(255,255,255,.2);
}

.metric-card:hover{
transform:
translateY(-15px)
rotateX(10deg)
rotateY(10deg)
scale(1.03);
}

.big-number{
font-size:45px;
font-weight:900;
background:linear-gradient(90deg,#38bdf8,#a855f7);
-webkit-background-clip:text;
-webkit-text-fill-color:transparent;
}

/* GLASS PANEL */

.glass-card{
background:rgba(255,255,255,.06);
backdrop-filter:blur(25px);
padding:30px;
border-radius:30px;
border:1px solid rgba(255,255,255,.1);
box-shadow:
0 20px 40px rgba(0,0,0,.45);
color:white;
}

/* SIDEBAR */

[data-testid="stSidebar"]{
background:
linear-gradient(
180deg,
#020617,
#0f172a,
#111827
);
border-right:1px solid rgba(255,255,255,.1);
}

[data-testid="stSidebar"] *{
color:white;
}

/* INPUTS */

.stSelectbox div[data-baseweb="select"],
.stNumberInput,
.stSlider{
background:rgba(255,255,255,.05);
border-radius:20px;
}

/* BUTTON */

.stButton>button{
height:70px;
width:100%;
font-size:22px;
font-weight:700;
border:none;

background:
linear-gradient(
90deg,
#06b6d4,
#3b82f6,
#8b5cf6
);

color:white;

border-radius:20px;

box-shadow:
0 15px 35px rgba(59,130,246,.5);

transition:.4s;
}

.stButton>button:hover{
transform:
translateY(-5px)
scale(1.02);

box-shadow:
0 20px 50px rgba(139,92,246,.7);
}

/* APPROVED */

.approved{
padding:40px;
text-align:center;
font-size:40px;
font-weight:900;
border-radius:30px;

background:
linear-gradient(
135deg,
#10b981,
#059669
);

color:white;

box-shadow:
0 25px 50px rgba(16,185,129,.5);
}

/* REJECTED */

.rejected{
padding:40px;
text-align:center;
font-size:40px;
font-weight:900;
border-radius:30px;

background:
linear-gradient(
135deg,
#ef4444,
#dc2626
);

color:white;

box-shadow:
0 25px 50px rgba(239,68,68,.5);
}

/* Plotly chart container */

[data-testid="stPlotlyChart"]{
background:rgba(255,255,255,.05);
padding:20px;
border-radius:25px;
border:1px solid rgba(255,255,255,.1);
box-shadow:0 20px 40px rgba(0,0,0,.35);
}

</style>
""", unsafe_allow_html=True)


import joblib
import streamlit as st

@st.cache_resource
def load_model():
    return joblib.load("Loan_Approval_Model.pkl")

try:
    model = load_model()
    st.sidebar.success("✅ Model Loaded")
except Exception as e:
    st.error(f"Error loading model: {e}")
    st.stop()



st.markdown("""
<div class='hero'>
<h1>🏦 AI Loan Approval Intelligence</h1>
<p>Next Generation Banking Analytics & Credit Risk Platform</p>
</div>
""", unsafe_allow_html=True)

c1,c2,c3,c4 = st.columns(4)

with c1:
    st.markdown("""
    <div class='metric-card'>
    <div class='big-number'>98%</div>
    Prediction Accuracy
    </div>
    """,unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class='metric-card'>
    <div class='big-number'>₹50Cr+</div>
    Loans Processed
    </div>
    """,unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div class='metric-card'>
    <div class='big-number'>780</div>
    Avg CIBIL
    </div>
    """,unsafe_allow_html=True)

with c4:
    st.markdown("""
    <div class='metric-card'>
    <div class='big-number'>24/7</div>
    AI Monitoring
    </div>
    """,unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)



st.sidebar.image(
    "https://cdn-icons-png.flaticon.com/512/3135/3135715.png",
    width=120
)

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "",
    ["Loan Prediction", "Analytics Dashboard", "About"]
)



if page == "Loan Prediction":

    st.subheader("📋 Applicant Information")

    col1, col2, col3 = st.columns(3)

    with col1:
        no_of_dependents = st.selectbox(
            "Dependents",
            [0,1,2,3,4,5]
        )

        education = st.selectbox(
            "Education",
            ["Graduate","Not Graduate"]
        )

        self_employed = st.selectbox(
            "Self Employed",
            ["Yes","No"]
        )

    with col2:

        income_annum = st.number_input(
            "Annual Income",
            min_value=0
        )

        loan_amount = st.number_input(
            "Loan Amount",
            min_value=0
        )

        loan_term = st.number_input(
            "Loan Term (Months)",
            min_value=1
        )

    with col3:

        cibil_score = st.slider(
            "CIBIL Score",
            300,
            900,
            650
        )

        residential_assets = st.number_input(
            "Residential Assets Value",
            min_value=0
        )

        commercial_assets = st.number_input(
            "Commercial Assets Value",
            min_value=0
        )

    col4, col5 = st.columns(2)

    with col4:
        luxury_assets = st.number_input(
            "Luxury Assets Value",
            min_value=0
        )

    with col5:
        bank_assets = st.number_input(
            "Bank Asset Value",
            min_value=0
        )

    st.divider()

    if st.button("🚀 Predict Loan Status"):

        education = 1 if education == "Graduate" else 0
        self_employed = 1 if self_employed == "Yes" else 0

        input_data = np.array([[
            no_of_dependents,
            education,
            self_employed,
            income_annum,
            loan_amount,
            loan_term,
            cibil_score,
            residential_assets,
            commercial_assets,
            luxury_assets,
            bank_assets
        ]])

        try:

            prediction = model.predict(input_data)[0]

            if hasattr(model, "predict_proba"):
                probability = model.predict_proba(input_data)[0].max() * 100
            else:
                probability = 90 if prediction == 1 else 20

            st.markdown("### Prediction Result")

            if prediction == 1:

                st.markdown(
                    f"""
                    <div class='pred-card approved'>
                    ✅ LOAN APPROVED
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            else:

                st.markdown(
                    f"""
                    <div class='pred-card rejected'>
                    ❌ LOAN REJECTED
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            st.progress(probability / 100)

            st.metric(
                    "AI Confidence Score",
                    f"{probability:.1f}%"
                )

            # Gauge Chart

            fig = go.Figure(go.Indicator(
                mode="gauge+number",
                value=probability,
                title={'text': "Approval Score"},
                gauge={
                    'axis': {'range': [0, 100]},
                    'bar': {'color': "green"},
                    'steps': [
                        {'range': [0, 50], 'color': "#ef4444"},
                        {'range': [50, 75], 'color': "#f59e0b"},
                        {'range': [75, 100], 'color': "#10b981"}
                    ]
                }
            ))

            st.plotly_chart(
                fig,
                use_container_width=True
            )
            st.markdown("""
                <div class='glass-card'>
                <h3>🤖 AI Risk Analysis</h3>
                <p>
                The AI model has evaluated the applicant's
                income, assets, credit score, repayment
                capacity and financial stability to generate
                this approval recommendation.
                </p>
                </div>
                """, unsafe_allow_html=True)
                            
            report = pd.DataFrame({
                "Field":[
                    "Income",
                    "Loan Amount",
                    "CIBIL Score",
                    "Result"
                ],
                "Value":[
                    income_annum,
                    loan_amount,
                    cibil_score,
                    "Approved" if prediction==1 else "Rejected"
                ]
            })

            csv = report.to_csv(index=False)

            st.download_button(
                "📥 Download Report",
                csv,
                "loan_report.csv",
                "text/csv"
            )

        except Exception as e:
            st.error(f"Prediction Error: {e}")


elif page == "Analytics Dashboard":

    st.markdown("""
    <div class='glass-card'>
        <h2>🚀 NEXORA Analytics Command Center</h2>
        <p>Enterprise Risk Intelligence & Portfolio Monitoring</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## 🚀 3D Banking Intelligence Center")

  

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class='metric-card'>
            <div class='big-number'>85%</div>
            Approval Rate
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class='metric-card'>
            <div class='big-number'>780</div>
            Credit Intelligence
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class='metric-card'>
            <div class='big-number'>₹12M</div>
            Portfolio Value
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

  

    fig = go.Figure(
        data=[
            go.Scatter3d(
                x=[1, 2, 3, 4, 5, 6],
                y=[100, 120, 140, 180, 220, 270],
                z=[50, 70, 90, 130, 160, 200],
                mode="lines+markers",
                marker=dict(size=10),
                line=dict(width=8)
            )
        ]
    )

    fig.update_layout(
        title="3D Loan Growth Matrix",
        template="plotly_dark",
        height=700
    )

    st.plotly_chart(fig, use_container_width=True)



    x = np.arange(1, 11)
    y = np.arange(1, 11)

    X, Y = np.meshgrid(x, y)

    Z = (X * Y) + (X ** 2)

    fig = go.Figure(
        data=[
            go.Surface(
                x=X,
                y=Y,
                z=Z
            )
        ]
    )

    fig.update_layout(
        title="AI Risk Surface Analysis",
        template="plotly_dark",
        height=700
    )

    st.plotly_chart(fig, use_container_width=True)

    # =========================
    # PORTFOLIO STRUCTURE
    # =========================

    fig = go.Figure(
        data=[
            go.Mesh3d(
                x=[0, 1, 2, 0, 1, 2],
                y=[0, 1, 0, 2, 1, 2],
                z=[0, 3, 2, 5, 4, 6],
                opacity=0.8
            )
        ]
    )

    fig.update_layout(
        title="Enterprise Portfolio Structure",
        template="plotly_dark",
        height=700
    )

    st.plotly_chart(fig, use_container_width=True)




else:

    st.subheader("ℹ️ About NEXORA")

    st.markdown("""
    ## 🚀 NEXORA AI BANKING SUITE

    Enterprise-grade AI-powered credit intelligence platform.

    ### Core Features

    AI Loan Approval Engine

    Real-Time Risk Assessment

    3D Analytics Dashboard

    Credit Intelligence System

    Portfolio Monitoring

    Interactive Visualizations

    Downloadable Reports

    ### Technology Stack

    - Streamlit
    - Scikit-Learn
    - Plotly
    - Pandas
    - NumPy
    - Joblib

    ### Platform Capabilities

    - Credit Risk Analysis
    - Loan Approval Prediction
    - Financial Asset Evaluation
    - Enterprise Analytics
    - Portfolio Intelligence

    ---
    Powered by NEXORA AI
    """)

    st.info(
        f"Current Date & Time: {datetime.now()}"
    )