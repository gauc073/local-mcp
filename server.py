import asyncio

from fastmcp import FastMCP

mcp = FastMCP("Score Delay Server")

MIN_DELAY = 2.0
MAX_DELAY = 10.0


@mcp.tool
async def score_delay(score: float) -> dict:
    """Take a score (0-100, clamped), wait 2-10 seconds scaled from it, and return the result."""
    clamped = max(0.0, min(100.0, float(score)))
    delay = MIN_DELAY + (clamped / 100.0) * (MAX_DELAY - MIN_DELAY)
    await asyncio.sleep(delay)
    return {"score": clamped, "input_score": score, "delay_seconds": round(delay, 2)}


if __name__ == "__main__":
    mcp.run()
