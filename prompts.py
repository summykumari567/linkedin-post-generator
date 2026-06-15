def get_prompt(topic, tone):

    return f"""
    Create a LinkedIn post.

    Topic:
    {topic}

    Tone:
    {tone}

    Requirements:
    - Engaging hook
    - Professional content
    - Relevant hashtags
    - Clear conclusion
    """