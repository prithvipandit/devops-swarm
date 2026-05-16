import os
import subprocess

def fetch_github_issue(issue_id: str) -> str:
    """
    Fetches the details of a GitHub issue.
    For this demo, it returns a hardcoded mock issue.
    """
    if str(issue_id) == "42":
        return """
        Issue #42: Division by zero in calculate_success_rate
        Description: When calculate_success_rate is called with total_attempts = 0, 
        it crashes with a ZeroDivisionError. 
        It should return 0.0 if total_attempts is 0 to avoid crashing. 
        Please fix this bug in target_repo/utils.py and ensure tests pass.
        """
    return f"Issue #{issue_id} not found."

def read_code_file(file_path: str) -> str:
    """
    Reads the content of a local file.
    """
    if not os.path.exists(file_path):
        return f"Error: File '{file_path}' does not exist."
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        return f"Error reading file '{file_path}': {str(e)}"

def write_code_patch(file_path: str, new_content: str) -> str:
    """
    Overwrites the specified file with new_content.
    """
    try:
        # Ensure the directory exists
        os.makedirs(os.path.dirname(os.path.abspath(file_path)), exist_ok=True)
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        return f"Successfully updated '{file_path}'."
    except Exception as e:
        return f"Error writing to file '{file_path}': {str(e)}"

def execute_test_suite() -> str:
    """
    Runs pytest on the target_repo directory and returns the console output.
    """
    try:
        # Run pytest specifically on the target_repo folder
        result = subprocess.run(
            ["pytest", "target_repo/"], 
            capture_output=True, 
            text=True
        )
        # Combine stdout and stderr
        output = result.stdout + "\n" + result.stderr
        
        if result.returncode == 0:
            return f"Tests passed successfully!\n\n{output}"
        else:
            return f"Tests failed.\n\n{output}"
    except Exception as e:
        return f"Error executing test suite: {str(e)}"
