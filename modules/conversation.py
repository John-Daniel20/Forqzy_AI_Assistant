conversation = []


def add_message(role, message):
    conversation.append({
        "role": role,
        "content": message
    })

    # Keep only the last 10 messages
    if len(conversation) > 10:
        conversation.pop(0)


def get_history():
    return conversation


def clear_history():
    conversation.clear()