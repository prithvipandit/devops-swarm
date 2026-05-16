import streamlit as st
import os
import sys
import contextlib
import io
import threading
from agents import user_proxy, triage_agent, developer_agent, security_agent, validator_agent

st.set_page_config(layout="wide", page_title="Autonomous DevOps Swarm", page_icon="🤖")

st.title("Autonomous DevOps Swarm")
st.markdown("This multi-agent system automatically triages issues, writes code, reviews security, and validates tests.")

if "messages" not in st.session_state:
    st.session_state["messages"] = []
if "running" not in st.session_state:
    st.session_state["running"] = False
if "chat_result" not in st.session_state:
    st.session_state["chat_result"] = None

col1, col2 = st.columns([1, 1])

def run_swarm():
    try:
        # We use standard stdout capture just to log to terminal as well
        chat_results = user_proxy.initiate_chats(
            [
                {
                    "recipient": triage_agent,
                    "message": "Fix GitHub Issue #42.",
                    "max_turns": 2,
                    "summary_method": "last_msg",
                },
                {
                    "recipient": developer_agent,
                    "message": "Here is the triage report. Please read the code, fix the bug, and save the patch. Note: The code is in 'target_repo/utils.py'. Context: ",
                    "max_turns": 3,
                    "summary_method": "last_msg",
                },
                {
                    "recipient": security_agent,
                    "message": "Review the applied patch for security vulnerabilities. Report if safe.",
                    "max_turns": 2,
                    "summary_method": "last_msg",
                },
                {
                    "recipient": validator_agent,
                    "message": "Run the local test suite using the tool. Ensure the fix passes.",
                    "max_turns": 2,
                    "summary_method": "last_msg",
                }
            ]
        )
        st.session_state["chat_result"] = chat_results
    except Exception as e:
        st.session_state["chat_result"] = f"Error: {str(e)}"
    finally:
        st.session_state["running"] = False

with col1:
    st.subheader("Agent Communication Log")
    if st.button("🚀 Trigger Swarm on Issue #42"):
        st.session_state["running"] = True
        st.session_state["messages"] = []
        st.session_state["chat_result"] = None
        
        with st.spinner("Swarm is actively working..."):
            # Execute synchronously for simplicity in this demo
            run_swarm()
            
    if st.session_state["chat_result"]:
        results = st.session_state["chat_result"]
        if isinstance(results, list):
            for i, res in enumerate(results):
                agent_names = ["Triage Agent", "Developer Agent", "Security Agent", "Validator Agent"]
                st.markdown(f"### Phase {i+1}: {agent_names[i]}")
                for msg in res.chat_history:
                    role = msg.get("role", "unknown")
                    name = msg.get("name", role)
                    content = msg.get("content", "")
                    # Don't show empty content (e.g. tool calls with no content)
                    if content:
                        with st.chat_message(role):
                            st.markdown(f"**{name}**: {content}")
        else:
            st.error(results)

with col2:
    st.subheader("Target Repository Live View")
    
    file_path = "target_repo/utils.py"
    if os.path.exists(file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            code = f.read()
        st.code(code, language="python")
    else:
        st.warning("File not found.")
        
    st.subheader("Test Suite View")
    test_file_path = "target_repo/test_utils.py"
    if os.path.exists(test_file_path):
        with open(test_file_path, "r", encoding="utf-8") as f:
            test_code = f.read()
        st.code(test_code, language="python")
    
    if st.button("Refresh Code View"):
        st.rerun()
