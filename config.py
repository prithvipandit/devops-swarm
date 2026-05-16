import os
from dotenv import load_dotenv

load_dotenv()

# We will support standard OpenAI format or Azure based on env vars
# If AZURE_OPENAI_API_KEY is set, we use Azure, else standard OpenAI.
# For demo purposes, we can use a mock/fake model if no key is provided, or rely on standard AutoGen behavior.

def get_llm_config():
    """
    Returns the AutoGen llm_config dictionary.
    """
    azure_api_key = os.environ.get("AZURE_OPENAI_API_KEY")
    openai_api_key = os.environ.get("OPENAI_API_KEY")
    
    if azure_api_key:
        config_list = [
            {
                "model": os.environ.get("AZURE_OPENAI_MODEL", "gpt-4o"),
                "api_key": azure_api_key,
                "base_url": os.environ.get("AZURE_OPENAI_ENDPOINT"),
                "api_type": "azure",
                "api_version": os.environ.get("AZURE_OPENAI_API_VERSION", "2024-02-15-preview")
            }
        ]
    else:
        # Fallback to standard OpenAI if Azure is not configured
        config_list = [
            {
                "model": os.environ.get("OPENAI_MODEL", "gpt-4o"),
                "api_key": openai_api_key or "sk-dummy-key-for-testing"
            }
        ]

    return {
        "config_list": config_list,
        "temperature": 0.2,
        "seed": 42 # For reproducibility
    }

llm_config = get_llm_config()
