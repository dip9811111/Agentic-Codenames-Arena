# Fake tool call generator when human user is playing

def create_agent_fake_tool_call():
    from langchain_core.messages import AIMessage
    from uuid import uuid4
    """Creates a fake AIMessage that mimics an LLM tool call"""
    tool_call_id = str(uuid4())

    fake_message = AIMessage(
        content="",
        tool_calls=[
            {
                "name": "TeamFinalChoice",
                "args": {
                    "guesses": ['STOP_TURN'],
                },
                "id": tool_call_id,
                "type": "tool_call"
            }
        ]
    )

    return fake_message
