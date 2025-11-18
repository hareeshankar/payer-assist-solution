import streamlit as st
from pages import eligibility_check, prior_authorization, claim_denial_resolution

st.set_page_config(
    page_title="Unified Payer Assist Solution",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    </style>
    """, unsafe_allow_html=True)

with st.sidebar:
    st.markdown("# 🏥 Payer Assist")
    st.markdown("### Unified Healthcare Solution")
    st.markdown("---")

    page = st.radio(
        "Select Module:",
        [
            "🏠 Home",
            "🔍 Eligibility Check",
            "📋 Prior Authorization",
            "⚠️ Claim Denial Resolution"
        ],
        label_visibility="collapsed"
    )

    st.markdown("---")
    st.markdown("### About")
    st.info("""
    **Unified Payer Assist Solution**

    An AI-powered platform for:
    - Real-time eligibility verification
    - Prior authorization management
    - Claim denial resolution

    Powered by intelligent agents for seamless healthcare operations.
    """)

    st.markdown("---")
    st.caption("🔒 PoC Demo | Mock Data Only")

if page == "🏠 Home":
    st.markdown('<p class="main-header">🏥 Unified Payer Assist Solution</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Streamline healthcare operations with AI-powered intelligent agents</p>', unsafe_allow_html=True)

    st.markdown("---")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### 🔍 Eligibility Check")
        st.markdown("""
        **Real-time Benefits Verification**

        - Member eligibility status
        - Coverage details (Medical, Pharmacy, Dental, Vision)
        - Deductible and out-of-pocket tracking
        - Copay information
        - Plan benefits summary

        *Instant verification in seconds*
        """)
        st.markdown("**Status:** ✅ Active")

    with col2:
        st.markdown("### 📋 Prior Authorization")
        st.markdown("""
        **Smart PA Management**

        - Authorization status tracking
        - Clinical policy review
        - Automated appeal letter generation
        - Peer-to-peer request creation
        - Real-time status updates

        *Reduce administrative burden*
        """)
        st.markdown("**Status:** ✅ Active")

    with col3:
        st.markdown("### ⚠️ Claim Denial Resolution")
        st.markdown("""
        **Intelligent Denial Analysis**

        - Denial code interpretation
        - Root cause analysis
        - Resolution recommendations
        - Automated appeal generation
        - Resubmission guidance

        *Maximize claim recovery*
        """)
        st.markdown("**Status:** ✅ Active")

    st.markdown("---")

    st.markdown("## 🚀 Key Features")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        ### 🤖 AI-Powered Agents
        - Autonomous workflow execution
        - Multi-system data retrieval
        - Intelligent decision support
        - Natural language processing

        ### 📊 Real-Time Analytics
        - Live data synchronization
        - Performance dashboards
        - Trend analysis
        - Actionable insights
        """)

    with col2:
        st.markdown("""
        ### 🔄 Seamless Integration
        - EMR/EHR systems
        - Payer portals
        - Practice management systems
        - Claims clearinghouses

        ### 📝 Document Automation
        - Appeal letter generation
        - Peer-to-peer requests
        - Clinical documentation
        - Compliance reports
        """)

    st.markdown("---")

    st.markdown("## 📈 Benefits")

    metrics_col1, metrics_col2, metrics_col3, metrics_col4 = st.columns(4)

    with metrics_col1:
        st.metric(
            label="Time Saved",
            value="75%",
            delta="vs manual processing"
        )

    with metrics_col2:
        st.metric(
            label="Approval Rate",
            value="92%",
            delta="+18% improvement"
        )

    with metrics_col3:
        st.metric(
            label="Response Time",
            value="< 30s",
            delta="Real-time processing"
        )

    with metrics_col4:
        st.metric(
            label="Cost Reduction",
            value="60%",
            delta="Operational savings"
        )

    st.markdown("---")

    st.markdown("## 🎯 Quick Start Guide")

    with st.expander("📘 How to Use This Demo", expanded=True):
        st.markdown("""
        ### Step 1: Select a Module
        Choose from the three available modules in the sidebar:
        - **Eligibility Check** - Verify member coverage
        - **Prior Authorization** - Check PA status
        - **Claim Denial Resolution** - Analyze and resolve denials

        ### Step 2: Enter Test Data
        Each module has sample IDs available in the sidebar:
        - Member IDs (M123456, M789012, M345678)
        - PA Numbers (PA-2024-12345, PA-2024-67890, PA-2024-11111)
        - Claim IDs (CLM-2024-88901, CLM-2024-77802, etc.)

        ### Step 3: Review Agent Results
        Watch the AI agents:
        - Fetch data from multiple systems
        - Analyze policies and criteria
        - Generate actionable recommendations
        - Create ready-to-use documents

        ### Step 4: Download Documents
        Export generated documents:
        - Appeal letters
        - Peer-to-peer requests
        - Resubmission summaries
        """)

    st.markdown("---")

    st.success("""
    ### 🎬 Ready to Demo?

    Select a module from the sidebar to begin exploring the Unified Payer Assist Solution.

    **Tip:** Start with Eligibility Check to verify member information, then proceed to Prior Authorization or Claim Denial Resolution.
    """)

elif page == "🔍 Eligibility Check":
    eligibility_check.render()

elif page == "📋 Prior Authorization":
    prior_authorization.render()

elif page == "⚠️ Claim Denial Resolution":
    claim_denial_resolution.render()
