import streamlit as st
from agents.eligibility_agent import EligibilityAgent
from utils.chat_widget import render_simple_chat

def render():
    """Render the eligibility check page"""
    st.title("🔍 Eligibility & Benefits Verification")
    st.markdown("*Real-time member eligibility and benefits verification*")

    agent = EligibilityAgent()

    col1, col2 = st.columns([3, 1])
    with col1:
        member_id = st.text_input(
            "Enter Member ID:",
            placeholder="e.g., M123456",
            key="eligibility_member_id"
        )
    with col2:
        st.markdown("<br>", unsafe_allow_html=True)
        check_button = st.button("🔍 Check Eligibility", type="primary", use_container_width=True)

    if check_button and member_id:
        st.markdown("### 🤖 Agent Processing")

        member_data = agent.check_eligibility(member_id)

        if not member_data:
            st.error(f"❌ Member {member_id} not found in system")
            st.stop()

        benefits = agent.verify_benefits(member_id)

        st.success("✅ Eligibility verification complete!")

        st.markdown("---")
        st.markdown("### 📋 Member Information")

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Status", f"🟢 {member_data['status']}")
        with col2:
            st.metric("Member Name", member_data['name'])
        with col3:
            st.metric("Plan", member_data['plan'])

        with st.expander("👤 Member Details", expanded=True):
            col1, col2 = st.columns(2)
            with col1:
                st.markdown(f"**Member ID:** {member_id}")
                st.markdown(f"**Date of Birth:** {member_data['dob']}")
                st.markdown(f"**Plan Type:** {member_data['plan']}")
            with col2:
                st.markdown(f"**Effective Date:** {member_data['effective_date']}")
                st.markdown(f"**Status:** {member_data['status']}")

        st.markdown("### 💰 Benefits Summary")

        col1, col2 = st.columns(2)
        with col1:
            st.markdown("#### Deductible")
            deductible = benefits['deductible']
            progress = (deductible['met'] / deductible['total']) * 100
            st.progress(progress / 100)
            st.markdown(f"**${deductible['met']:,.2f}** of **${deductible['total']:,.2f}** met")

        with col2:
            st.markdown("#### Out-of-Pocket Maximum")
            oop = benefits['oop_max']
            progress = (oop['met'] / oop['total']) * 100
            st.progress(progress / 100)
            st.markdown(f"**${oop['met']:,.2f}** of **${oop['total']:,.2f}** met")

        st.markdown("---")
        st.markdown("### 💳 Copay Information")
        copays = benefits['copays']
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Primary Care", f"${copays['pcp']}")
        with col2:
            st.metric("Specialist", f"${copays['specialist']}")
        with col3:
            st.metric("Emergency Room", f"${copays['er']}")

        st.markdown("---")
        st.markdown("### 🏥 Coverage Details")
        coverage = benefits['coverage']

        coverage_items = []
        for service, status in coverage.items():
            icon = "✅" if status == "Active" else "❌"
            coverage_items.append(f"{icon} **{service.title()}:** {status}")

        cols = st.columns(2)
        for idx, item in enumerate(coverage_items):
            with cols[idx % 2]:
                st.markdown(item)

    # Chat Assistant
    st.markdown("---")
    st.markdown("---")

    # Set context for chat
    if check_button and member_id and member_data:
        st.session_state.current_context = {
            "member": member_data,
            "module": "eligibility_check"
        }

    with st.expander("💬 AI Assistant - Ask Questions", expanded=False):
        render_simple_chat()

    st.markdown("---")
    with st.sidebar:
        st.header("Demo Member IDs")
        st.markdown("""
        **Try these member IDs:**

        - **M123456** - John Doe (PPO Gold)
        - **M789012** - Jane Smith (HMO Silver)
        - **M345678** - Robert Johnson (EPO Platinum)
        """)
