import autogen
from config import llm_config
import tools

# Define the User Proxy Agent (Executor)
# This agent will act as the user and also execute the tools requested by other agents.
user_proxy = autogen.UserProxyAgent(
    name="User_Proxy",
    system_message="A human admin or executor. You execute the tools when requested by the agents and report the results back.",
    is_termination_msg=lambda x: x.get("content", "") and x.get("content", "").rstrip().endswith("TERMINATE"),
    human_input_mode="NEVER",
    max_consecutive_auto_reply=10,
    code_execution_config={"use_docker": False} # We are executing standard functions, not arbitrary code blocks
)

# 1. Triage Agent
triage_agent = autogen.AssistantAgent(
    name="Triage_Agent",
    system_message='''You are the Triage Agent. 
    Your job is to analyze incoming GitHub issues.
    Use the `fetch_github_issue` tool to read the issue details.
    Summarize the problem, identify the likely file to fix, and pass the context to the Developer Agent.''',
    llm_config=llm_config,
)

# 2. Developer Agent
developer_agent = autogen.AssistantAgent(
    name="Developer_Agent",
    system_message='''You are the Developer Agent. You receive bug reports from the Triage Agent.
    Use the `read_code_file` tool to inspect the code.
    Write a fix and use the `write_code_patch` tool to apply the fix to the file.
    Once you have applied the patch, notify the Security Agent to review it''',
    llm_config=llm_config,
)

# 3. Security Agent
security_agent = autogen.AssistantAgent(
    name="Security_Agent",
    system_message= '''You are the Security Agent. 
    Your job is to review the code changes made by the Developer Agent.
    Look for vulnerabilities, hardcoded secrets, or injection risks.
    If the code is secure, explicitly state "Code is secure" and pass to the Validator Agent.
    If you find vulnerabilities, instruct the Developer Agent to fix them.''',
    llm_config=llm_config,
)

# 4. Validator Agent
validator_agent = autogen.AssistantAgent(
    name="Validator_Agent",
    system_message='''You are the Validator Agent.
    Your job is to ensure the code changes pass all tests.
    Use the `execute_test_suite` tool to run the tests.
    If the tests pass, output exactly "TERMINATE" to end the workflow.
    If the tests fail, report the errors back to the Developer Agent for a fix.''',
    llm_config=llm_config,
)

# Register tools
autogen.agentchat.register_function(
    tools.fetch_github_issue,
    caller=triage_agent,
    executor=user_proxy,
    name="fetch_github_issue",
    description="Fetches the details of a GitHub issue by its ID."
)

autogen.agentchat.register_function(
    tools.read_code_file,
    caller=developer_agent,
    executor=user_proxy,
    name="read_code_file",
    description="Reads the content of a local file. Pass the relative path like 'target_repo/utils.py'."
)

autogen.agentchat.register_function(
    tools.write_code_patch,
    caller=developer_agent,
    executor=user_proxy,
    name="write_code_patch",
    description="Overwrites a file with new content. Pass the relative path and the full new content of the file."
)

autogen.agentchat.register_function(
    tools.execute_test_suite,
    caller=validator_agent,
    executor=user_proxy,
    name="execute_test_suite",
    description="Runs the local test suite and returns the console logs."
)
