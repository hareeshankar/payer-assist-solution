import streamlit as st
from agents.claim_denial_agent import ClaimDenialAgent
from agents.eligibility_agent import EligibilityAgent
from utils.claude_api import ClaudeAPI
from utils.chat_widget import render_simple_chat

def render():
    """Render the claim denial resolution page"""
    st.title("⚠️ Claim Denial Resolution Assistant")
    st.markdown("*AI-powered claim denial analysis and resolution recommendations*")

    claim_agent = ClaimDenialAgent()
    elig_agent = EligibilityAgent()
    claude_api = ClaudeAPI()

    if 'current_claim_id' not in st.session_state:
        st.session_state.current_claim_id = None
    if 'claim_data' not in st.session_state:
        st.session_state.claim_data = None
    if 'show_claim_appeal' not in st.session_state:
        st.session_state.show_claim_appeal = False

    col1, col2 = st.columns([3, 1])
    with col1:
        claim_id = st.text_input(
            "Enter Claim ID:",
            placeholder="e.g., CLM-2024-88901",
            key="claim_input"
        )
    with col2:
        st.markdown("<br>", unsafe_allow_html=True)
        search_button = st.button("🔍 Analyze Claim", type="primary", use_container_width=True)

    if search_button and claim_id:
        st.session_state.current_claim_id = claim_id
        st.session_state.show_claim_appeal = False

        st.markdown("### 🤖 Agent Processing")

        claim_data = claim_agent.fetch_claim(claim_id)

        if not claim_data:
            st.error(f"❌ Claim {claim_id} not found in system")
            st.stop()

        st.session_state.claim_data = claim_data

        member_data = elig_agent.check_eligibility(claim_data['member_id'])

        denial_analysis = None
        if claim_data['status'] in ['Denied', 'Partially Denied']:
            denial_analysis = claim_agent.analyze_denial_code(claim_data['denial_code'])

        st.success("✅ Claim analysis complete!")

        st.markdown("---")
        st.markdown("### 📋 Claim Details")

        status_colors = {
            "Paid": "🟢",
            "Denied": "🔴",
            "Partially Denied": "🟡"
        }

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Status", f"{status_colors.get(claim_data['status'], '⚪')} {claim_data['status']}")
        with col2:
            st.metric("Member", member_data['name'])
        with col3:
            st.metric("Billed Amount", f"${claim_data['billed_amount']:,.2f}")

        with st.expander("📄 Full Claim Information", expanded=True):
            col1, col2 = st.columns(2)
            with col1:
                st.markdown(f"**Claim ID:** {claim_data['claim_id']}")
                st.markdown(f"**Member ID:** {claim_data['member_id']}")
                st.markdown(f"**Provider:** {claim_data['provider']}")
                st.markdown(f"**Service Date:** {claim_data['service_date']}")
                st.markdown(f"**Service Type:** {claim_data['service_type']}")
            with col2:
                st.markdown(f"**CPT Codes:** {', '.join(claim_data['cpt_codes'])}")
                st.markdown(f"**Diagnosis Codes:** {', '.join(claim_data['diagnosis_codes'])}")
                st.markdown(f"**Billed Amount:** ${claim_data['billed_amount']:,.2f}")
                if 'allowed_amount' in claim_data:
                    st.markdown(f"**Allowed Amount:** ${claim_data['allowed_amount']:,.2f}")
                if 'paid_amount' in claim_data:
                    st.markdown(f"**Paid Amount:** ${claim_data['paid_amount']:,.2f}")

        if denial_analysis:
            st.markdown("---")
            st.markdown("### 🔍 Denial Analysis")

            col1, col2 = st.columns([1, 2])
            with col1:
                st.error(f"""
                **Denial Code:** {claim_data['denial_code']}

                **Category:** {denial_analysis['category']}
                """)

            with col2:
                st.markdown("**Denial Reason:**")
                st.markdown(f"{claim_data['denial_reason']}")
                st.markdown(f"*{claim_data['denial_detail']}*")

            with st.expander("💡 Common Causes", expanded=True):
                for cause in denial_analysis['common_causes']:
                    st.markdown(f"- {cause}")

            with st.expander("✅ Resolution Steps", expanded=True):
                for i, step in enumerate(denial_analysis['resolution_steps'], 1):
                    st.markdown(f"{i}. {step}")

            st.markdown("---")
            st.markdown("### 📅 Recommended Next Steps")

            next_steps = claim_agent.suggest_next_steps(claim_data, denial_analysis)

            for step in next_steps:
                priority_colors = {
                    "High": "🔴",
                    "Medium": "🟡",
                    "Low": "🟢"
                }
                with st.container():
                    col1, col2, col3 = st.columns([2, 1, 1])
                    with col1:
                        st.markdown(f"**{step['action']}**")
                        st.caption(step['description'])
                    with col2:
                        st.markdown(f"Priority: {priority_colors[step['priority']]} {step['priority']}")
                    with col3:
                        st.markdown(f"Deadline: {step['deadline']}")
                    st.markdown("---")

            if claim_data.get('can_appeal'):
                st.markdown("### 📝 Appeal Options")

                col1, col2 = st.columns(2)
                with col1:
                    if st.button("📝 Generate Appeal Letter", use_container_width=True):
                        st.session_state.show_claim_appeal = "appeal"
                with col2:
                    if st.button("📋 Generate Corrected Claim Summary", use_container_width=True):
                        st.session_state.show_claim_appeal = "corrected"

        elif claim_data['status'] == "Paid":
            st.success("""
            ✅ **Claim Processed Successfully**

            This claim has been paid. No action required.
            """)

    if st.session_state.show_claim_appeal and st.session_state.claim_data:
        st.markdown("---")
        claim_data = st.session_state.claim_data
        denial_analysis = claim_agent.analyze_denial_code(claim_data.get('denial_code', ''))

        if st.session_state.show_claim_appeal == "appeal":
            st.markdown("### 📝 Claim Appeal Letter")

            # Show Claude API status
            if claude_api.is_configured():
                st.success("✨ AI-Enhanced Letter Generation Enabled")
            else:
                st.info("💡 Using template mode. Configure Claude API for AI-enhanced letters.")

            # Use Claude API for better appeal letters
            with st.spinner("Generating appeal letter..."):
                appeal_letter = claude_api.generate_claim_appeal(claim_data, denial_analysis)

            st.text_area("Generated Appeal Letter:", appeal_letter, height=500)
            st.download_button(
                label="⬇️ Download Appeal Letter",
                data=appeal_letter,
                file_name=f"Claim_Appeal_{st.session_state.current_claim_id}.txt",
                mime="text/plain"
            )

        elif st.session_state.show_claim_appeal == "corrected":
            st.markdown("### 📋 Corrected Claim Resubmission")

            corrections = st.multiselect(
                "Select corrections applied:",
                [
                    "Corrected CPT code",
                    "Updated modifiers",
                    "Added prior authorization reference",
                    "Submitted additional documentation",
                    "Corrected diagnosis codes",
                    "Updated service dates",
                    "Removed duplicate entries"
                ],
                default=["Added prior authorization reference"] if claim_data.get('missing_pa') else []
            )

            if corrections:
                corrected_summary = claim_agent.generate_corrected_claim_summary(claim_data, corrections)
                st.text_area("Corrected Claim Summary:", corrected_summary, height=400)
                st.download_button(
                    label="⬇️ Download Resubmission Summary",
                    data=corrected_summary,
                    file_name=f"Corrected_Claim_{st.session_state.current_claim_id}.txt",
                    mime="text/plain"
                )

    # Chat Assistant
    st.markdown("---")
    st.markdown("---")

    # Set context for chat
    if st.session_state.claim_data:
        st.session_state.current_context = {
            "claim": st.session_state.claim_data,
            "module": "claim_denial_resolution"
        }

    with st.expander("💬 AI Assistant - Ask Questions", expanded=False):
        render_simple_chat()

    st.markdown("---")
    with st.sidebar:
        st.header("Demo Claim IDs")
        st.markdown("""
        **Try these sample claims:**

        🔴 **Denied Claims:**
        - CLM-2024-88901 (Non-covered service)
        - CLM-2024-66703 (Missing PA)

        🟡 **Partially Denied:**
        - CLM-2024-77802 (Duplicate claim)

        🟢 **Paid Claims:**
        - CLM-2024-55604 (Processed)
        """)
