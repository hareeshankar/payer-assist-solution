import streamlit as st
from agents.prior_auth_agent import PriorAuthAgent
from agents.eligibility_agent import EligibilityAgent
from utils.claude_api import ClaudeAPI
from utils.chat_widget import render_simple_chat

def render():
    """Render the prior authorization page"""
    st.title("📋 Prior Authorization Assistant")
    st.markdown("*Intelligent agent for checking prior authorization status and generating next steps*")

    pa_agent = PriorAuthAgent()
    elig_agent = EligibilityAgent()
    claude_api = ClaudeAPI()

    if 'current_pa_number' not in st.session_state:
        st.session_state.current_pa_number = None
    if 'auth_data' not in st.session_state:
        st.session_state.auth_data = None
    if 'show_appeal' not in st.session_state:
        st.session_state.show_appeal = False

    col1, col2 = st.columns([3, 1])
    with col1:
        pa_number = st.text_input(
            "Enter Prior Authorization Number:",
            placeholder="e.g., PA-2024-12345",
            key="pa_input"
        )
    with col2:
        st.markdown("<br>", unsafe_allow_html=True)
        search_button = st.button("🔍 Check Status", type="primary", use_container_width=True)

    if search_button and pa_number:
        st.session_state.current_pa_number = pa_number
        st.session_state.show_appeal = False

        st.markdown("### 🤖 Agent Processing")

        auth_data = pa_agent.fetch_prior_auth(pa_number)

        if not auth_data:
            st.error(f"❌ Prior authorization {pa_number} not found in system")
            st.stop()

        st.session_state.auth_data = auth_data

        member_data = elig_agent.check_eligibility(auth_data['member_id'])
        policy_data = pa_agent.get_clinical_policy(auth_data['cpt_code'])
        pa_agent.analyze_determination(auth_data, policy_data)

        st.success("✅ Analysis complete!")

        st.markdown("---")
        st.markdown("### 📋 Prior Authorization Details")

        status_colors = {
            "Approved": "🟢",
            "Denied": "🔴",
            "Pending": "🟡"
        }

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Status", f"{status_colors.get(auth_data['status'], '⚪')} {auth_data['status']}")
        with col2:
            st.metric("Member", member_data['name'])
        with col3:
            st.metric("Service", auth_data['service'])

        with st.expander("📄 Full Authorization Details", expanded=True):
            col1, col2 = st.columns(2)
            with col1:
                st.markdown(f"**Member ID:** {auth_data['member_id']}")
                st.markdown(f"**CPT Code:** {auth_data['cpt_code']}")
                st.markdown(f"**Diagnosis:** {auth_data['diagnosis']}")
                st.markdown(f"**Requesting Provider:** {auth_data['requesting_provider']}")
            with col2:
                if auth_data['status'] == "Approved":
                    st.markdown(f"**Decision Date:** {auth_data['decision_date']}")
                    st.markdown(f"**Effective Date:** {auth_data['effective_date']}")
                    st.markdown(f"**Expiry Date:** {auth_data['expiry_date']}")
                    st.markdown(f"**Units Approved:** {auth_data['units_approved']}")
                elif auth_data['status'] == "Denied":
                    st.markdown(f"**Decision Date:** {auth_data['decision_date']}")
                    st.markdown(f"**Denial Reason:** {auth_data['denial_reason']}")
                    st.markdown(f"**Required Criteria:** {auth_data.get('required_criteria', 'N/A')}")
                elif auth_data['status'] == "Pending":
                    st.markdown(f"**Submitted Date:** {auth_data['submitted_date']}")
                    st.markdown(f"**Pending Reason:** {auth_data['pending_reason']}")
                    st.markdown(f"**Missing Information:** {auth_data.get('missing_info', 'N/A')}")

        if policy_data:
            with st.expander("📘 Clinical Policy Criteria"):
                st.markdown(f"**Policy:** {policy_data['policy_name']}")
                st.markdown("**Required Criteria:**")
                for criterion in policy_data['criteria']:
                    st.markdown(f"- {criterion}")

        st.markdown("---")
        st.markdown("### 💡 Recommended Next Steps")

        if auth_data['status'] == "Approved":
            st.success("""
            ✅ **Authorization Approved - No action required**

            - Service can be rendered between effective and expiry dates
            - Ensure provider is in-network for maximum benefit
            - Member should bring authorization number to appointment
            """)

        elif auth_data['status'] == "Denied":
            st.error(f"""
            ❌ **Authorization Denied**

            **Reason:** {auth_data['denial_reason']}
            """)

            st.info("""
            **Available Options:**
            1. **Submit Appeal** - Provide additional clinical documentation
            2. **Request Peer-to-Peer** - Physician discussion with medical director
            3. **Resubmit** - After addressing missing criteria
            """)

            col1, col2 = st.columns(2)
            with col1:
                if st.button("📝 Generate Appeal Letter", use_container_width=True):
                    st.session_state.show_appeal = True
            with col2:
                if st.button("📞 Request Peer-to-Peer", use_container_width=True):
                    st.session_state.show_appeal = "p2p"

        elif auth_data['status'] == "Pending":
            st.warning(f"""
            ⏳ **Authorization Pending Review**

            **Reason:** {auth_data['pending_reason']}

            **Missing Information:** {auth_data.get('missing_info', 'Under review')}
            """)

            st.info("""
            **Recommended Actions:**
            - Submit missing clinical documentation
            - Expected decision within 3-5 business days
            - Contact provider to expedite if urgent
            """)

    if st.session_state.show_appeal and st.session_state.auth_data:
        st.markdown("---")
        if st.session_state.show_appeal == "p2p":
            st.markdown("### 📞 Peer-to-Peer Review Request")
            p2p_letter = pa_agent.generate_peer_to_peer_request(
                st.session_state.current_pa_number,
                st.session_state.auth_data
            )
            st.text_area("Generated Request:", p2p_letter, height=400)
            st.download_button(
                label="⬇️ Download P2P Request",
                data=p2p_letter,
                file_name=f"P2P_Request_{st.session_state.current_pa_number}.txt",
                mime="text/plain"
            )
        else:
            st.markdown("### 📝 Appeal Letter Draft")

            # Show Claude API status
            if claude_api.is_configured():
                st.success("✨ AI-Enhanced Letter Generation Enabled")
            else:
                st.info("💡 Using template mode. Configure Claude API for AI-enhanced letters.")

            policy_data = pa_agent.get_clinical_policy(st.session_state.auth_data['cpt_code'])

            # Use Claude API for better appeal letters
            auth_data_with_number = st.session_state.auth_data.copy()
            auth_data_with_number['pa_number'] = st.session_state.current_pa_number

            with st.spinner("Generating appeal letter..."):
                appeal_letter = claude_api.generate_appeal_letter(
                    auth_data_with_number,
                    policy_data
                )

            st.text_area("Generated Appeal Letter:", appeal_letter, height=500)
            st.download_button(
                label="⬇️ Download Appeal Letter",
                data=appeal_letter,
                file_name=f"Appeal_{st.session_state.current_pa_number}.txt",
                mime="text/plain"
            )

    # Chat Assistant
    st.markdown("---")
    st.markdown("---")

    # Set context for chat
    if st.session_state.auth_data:
        st.session_state.current_context = {
            "prior_auth": st.session_state.auth_data,
            "module": "prior_authorization"
        }

    with st.expander("💬 AI Assistant - Ask Questions", expanded=False):
        render_simple_chat()

    st.markdown("---")
    with st.sidebar:
        st.header("Demo PA Numbers")
        st.markdown("""
        **Try these sample queries:**

        🟢 **Approved Auth:**
        - PA-2024-12345

        🔴 **Denied Auth:**
        - PA-2024-67890

        🟡 **Pending Auth:**
        - PA-2024-11111
        """)
