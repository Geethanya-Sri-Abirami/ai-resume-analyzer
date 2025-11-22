import language_tool_python

tool = language_tool_python.LanguageTool('en-US')

def grammar_score(text: str):
    matches = tool.check(text)
    error_count = len(matches)

    total_words = len(text.split())
    if total_words == 0:
        return {"errors": 0, "grammar_score": 100}

    # Simple scoring logic
    score = max(0, 100 - (error_count * 2))

    return {
        "errors": error_count,
        "grammar_score": score
    }
