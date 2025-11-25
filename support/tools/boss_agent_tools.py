# Fake tool call generator when human user is playing

def create_fake_tool_call(clue: str, clue_number: int):
    from langchain_core.messages import AIMessage
    from uuid import uuid4
    """Creates a fake AIMessage that mimics an LLM tool call"""
    tool_call_id = str(uuid4())

    fake_message = AIMessage(
        content="",
        tool_calls=[
            {
                "name": "ChooseWord",
                "args": {
                    "clue": clue,
                    "clue_number": clue_number
                },
                "id": tool_call_id,
                "type": "tool_call"
            }
        ]
    )

    return fake_message
