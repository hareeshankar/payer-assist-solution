import streamlit as st
from utils.claude_api import ClaudeAPI
from typing import Optional, Dict

def render_chat_widget(context_data: Optional[Dict] = None):
    """Render a floating chat widget in the bottom right corner"""

    # Initialize session state for chat
    if 'chat_open' not in st.session_state:
        st.session_state.chat_open = False
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []
    if 'chat_messages' not in st.session_state:
        st.session_state.chat_messages = []

    # Custom CSS for chat widget
    st.markdown("""
        <style>
        .chat-button {
            position: fixed;
            bottom: 20px;
            right: 20px;
            background-color: #1f77b4;
            color: white;
            border: none;
            border-radius: 50%;
            width: 60px;
            height: 60px;
            font-size: 24px;
            cursor: pointer;
            box-shadow: 0 4px 8px rgba(0,0,0,0.2);
            z-index: 1000;
            display: flex;
            align-items: center;
            justify-content: center;
        }
        .chat-button:hover {
            background-color: #1565a8;
            box-shadow: 0 6px 12px rgba(0,0,0,0.3);
        }
        .chat-container {
            position: fixed;
            bottom: 90px;
            right: 20px;
            width: 350px;
            height: 500px;
            background-color: white;
            border-radius: 10px;
            box-shadow: 0 4px 16px rgba(0,0,0,0.2);
            z-index: 999;
            display: flex;
            flex-direction: column;
        }
        .chat-header {
            background-color: #1f77b4;
            color: white;
            padding: 15px;
            border-radius: 10px 10px 0 0;
            font-weight: bold;
        }
        .chat-messages {
            flex: 1;
            overflow-y: auto;
            padding: 15px;
            background-color: #f8f9fa;
        }
        .chat-input-area {
            padding: 10px;
            border-top: 1px solid #ddd;
            background-color: white;
            border-radius: 0 0 10px 10px;
        }
        .message-user {
            background-color: #1f77b4;
            color: white;
            padding: 10px;
            border-radius: 10px;
            margin-bottom: 10px;
            max-width: 80%;
            margin-left: auto;
            text-align: right;
        }
        .message-assistant {
            background-color: #e9ecef;
            color: #333;
            padding: 10px;
            border-radius: 10px;
            margin-bottom: 10px;
            max-width: 80%;
        }
        .chat-badge {
            position: fixed;
            bottom: 70px;
            right: 25px;
            background-color: #dc3545;
            color: white;
            border-radius: 50%;
            width: 20px;
            height: 20px;
            font-size: 12px;
            display: flex;
            align-items: center;
            justify-content: center;
            z-index: 1001;
        }
        </style>
    """, unsafe_allow_html=True)

    # Chat toggle button
    col1, col2 = st.columns([10, 1])
    with col2:
        if st.button("💬", key="chat_toggle", help="Open AI Assistant"):
            st.session_state.chat_open = not st.session_state.chat_open

    # Chat window
    if st.session_state.chat_open:
        with st.container():
            st.markdown("### 🤖 AI Assistant")
            st.markdown("*Ask me anything about eligibility, prior auths, or claims*")
            st.markdown("---")

            # Display chat messages
            chat_container = st.container()
            with chat_container:
                for message in st.session_state.chat_messages:
                    if message["role"] == "user":
                        st.markdown(f"**You:** {message['content']}")
                    else:
                        st.markdown(f"**Assistant:** {message['content']}")
                    st.markdown("")

            # Chat input
            user_input = st.text_input(
                "Type your message...",
                key="chat_input",
                placeholder="e.g., What does denial code CO-50 mean?"
            )

            col1, col2, col3 = st.columns([1, 1, 3])
            with col1:
                send_button = st.button("Send", type="primary", use_container_width=True)
            with col2:
                clear_button = st.button("Clear", use_container_width=True)

            if clear_button:
                st.session_state.chat_messages = []
                st.session_state.chat_history = []
                st.rerun()

            if send_button and user_input:
                # Add user message
                st.session_state.chat_messages.append({
                    "role": "user",
                    "content": user_input
                })

                # Get AI response
                claude_api = ClaudeAPI()

                with st.spinner("Thinking..."):
                    response = claude_api.chat_response(
                        user_message=user_input,
                        context_data=context_data,
                        chat_history=st.session_state.chat_history
                    )

                # Add assistant response
                st.session_state.chat_messages.append({
                    "role": "assistant",
                    "content": response
                })

                # Update chat history for API
                st.session_state.chat_history.append({
                    "role": "user",
                    "content": user_input
                })
                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": response
                })

                st.rerun()

            # Quick suggestions
            st.markdown("---")
            st.markdown("**Quick questions:**")
            quick_questions = [
                "What is a prior authorization?",
                "How do I appeal a denial?",
                "What does CO-50 denial code mean?",
                "How long does an appeal take?"
            ]

            for i, question in enumerate(quick_questions):
                if st.button(question, key=f"quick_{i}", use_container_width=True):
                    st.session_state.chat_messages.append({
                        "role": "user",
                        "content": question
                    })

                    claude_api = ClaudeAPI()
                    response = claude_api.chat_response(
                        user_message=question,
                        context_data=context_data,
                        chat_history=st.session_state.chat_history
                    )

                    st.session_state.chat_messages.append({
                        "role": "assistant",
                        "content": response
                    })

                    st.session_state.chat_history.append({
                        "role": "user",
                        "content": question
                    })
                    st.session_state.chat_history.append({
                        "role": "assistant",
                        "content": response
                    })

                    st.rerun()


def render_simple_chat():
    """Render a simpler chat interface that works inside expanders"""

    st.markdown("**💬 Ask the AI Assistant**")
    st.caption("Get instant answers about eligibility, prior auths, claims, and policies")

    # Initialize session state
    if 'simple_chat_messages' not in st.session_state:
        st.session_state.simple_chat_messages = []
    if 'simple_chat_history' not in st.session_state:
        st.session_state.simple_chat_history = []

    # Display chat history
    if st.session_state.simple_chat_messages:
        st.markdown("---")
        for i, message in enumerate(st.session_state.simple_chat_messages):
            if message["role"] == "user":
                st.markdown(f"**You:** {message['content']}")
            else:
                st.info(f"**Assistant:** {message['content']}")
        st.markdown("---")

    # Quick question buttons
    st.markdown("**Quick questions:**")
    col1, col2 = st.columns(2)

    quick_questions = [
        "What is a prior authorization?",
        "How do I appeal a denial?",
        "What does CO-50 mean?",
        "How long does appeal take?"
    ]

    for i, question in enumerate(quick_questions):
        with col1 if i % 2 == 0 else col2:
            if st.button(question, key=f"quick_q_{i}", use_container_width=True):
                _process_chat_message(question)
                st.rerun()

    # Text input and send button (works inside expander)
    st.markdown("**Or ask your own question:**")
    user_input = st.text_area(
        "Type your question here...",
        key="chat_text_input",
        height=80,
        placeholder="e.g., What documentation is needed for this service?"
    )

    col1, col2 = st.columns([1, 3])
    with col1:
        if st.button("Send", type="primary", use_container_width=True):
            if user_input.strip():
                _process_chat_message(user_input)
                st.rerun()
    with col2:
        if st.button("Clear Chat", use_container_width=True):
            st.session_state.simple_chat_messages = []
            st.session_state.simple_chat_history = []
            st.rerun()


def _process_chat_message(user_message: str):
    """Helper function to process a chat message"""
    # Add user message
    st.session_state.simple_chat_messages.append({
        "role": "user",
        "content": user_message
    })

    # Get assistant response
    claude_api = ClaudeAPI()

    response = claude_api.chat_response(
        user_message=user_message,
        context_data=st.session_state.get('current_context'),
        chat_history=st.session_state.simple_chat_history
    )

    # Add assistant response
    st.session_state.simple_chat_messages.append({
        "role": "assistant",
        "content": response
    })

    # Update history
    st.session_state.simple_chat_history.append({
        "role": "user",
        "content": user_message
    })
    st.session_state.simple_chat_history.append({
        "role": "assistant",
        "content": response
    })
