from langchain.tools import tool

@tool("summarize_text", return_direct=False)
def summarize_text(txt: str) -> str:
    """Summarize arbitrary text (used when the agent chooses it)."""
    # Keep tools deterministic and side-effect free
    lines = [line.strip() for line in txt.splitlines() if line.strip()]
    snippet = " ".join(lines)[:3000]
    return f"Short summary request received. Text length={len(snippet)} chars.\n\n{snippet}"

