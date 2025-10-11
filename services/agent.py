from typing import List, Dict, Any
from pprint import pformat
from vertexai import agent_engines
import os
from dotenv import load_dotenv

load_dotenv()

USER_ID = "default_user"
REMOTE_APP = agent_engines.get(os.getenv("AGENT_ENGINE_RESOURCE_NAME"))
#SESSION_ID = REMOTE_APP.create_session(user_id=USER_ID)["id"]

async def get_response_from_agent(
    user_id : str, 
    session_id: str,
    message: str,
) -> List[Dict[str, Any]]:
    """Send the message to the backend and get a response.

    Args:
        message: Text content of the message.

    Returns:
        List of dictionaries representing the response from the backend service.
    """
    default_response = {"role": "assistant", "content": "No response from agent"}
    responses = []

    for event in REMOTE_APP.stream_query(
        user_id=user_id,
        session_id=session_id,
        message=message,
    ):
        parts = event.get("content", {}).get("parts", [])
        if parts:
            for part in parts:
                if part.get("function_call"):
                    formatted_call = f"```python\n{pformat(part.get('function_call'), indent=2, width=80)}\n```"
                    responses.append(
                        {
                            "role": "assistant",
                            "content": f"{part.get('function_call').get('name')}:\n{formatted_call}",
                            "metadata": {"title": "🛠️ Tool Call"},
                        }
                    )
                elif part.get("function_response"):
                    formatted_response = f"```python\n{pformat(part.get('function_response'), indent=2, width=80)}\n```"
                    responses.append(
                        {
                            "role": "assistant",
                            "content": formatted_response,
                            "metadata": {"title": "⚡ Tool Response"},
                        }
                    )
                elif part.get("text"):
                    responses.append(
                        {
                            "role": "assistant",
                            "content": part.get("text"),
                        }
                    )
                else:
                    formatted_unknown_parts = f"Unknown agent response part:\n\n```python\n{pformat(part, indent=2, width=80)}\n```"
                    responses.append(
                        {
                            "role": "assistant",
                            "content": formatted_unknown_parts,
                        }
                    )

    if not responses:
        return [default_response]

    return responses