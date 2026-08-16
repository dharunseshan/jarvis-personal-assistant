from dotenv import load_dotenv
import os

from livekit import agents
from livekit.agents import AgentSession, Agent, RoomInputOptions
from livekit.plugins import (
    google,
    noise_cancellation,
)
from guid import int1, int2  # Import instructions from guid.py

# Load .env file
load_dotenv()

class Assistant(Agent):
    def __init__(self) -> None:
        # Set Jarvis's main personality
        super().__init__(instructions=int1)

async def entrypoint(ctx: agents.JobContext):
    session = AgentSession(
        llm=google.beta.realtime.RealtimeModel(
            model="gemini-2.0-flash-live-001",
            voice="Puck",  # You can change voice here
            temperature=0.8,
            instructions=int1,  # Core instructions for Jarvis
            api_version="v1alpha",  # Required for gemini-2.0-flash-live-001
        )
    )

    await session.start(
        room=ctx.room,
        agent=Assistant(),
        room_input_options=RoomInputOptions(
            noise_cancellation=noise_cancellation.BVC(),  # Enable noise cancellation
        ),
    )

    await ctx.connect()

    # Jarvis greets with a dynamic instruction
    await session.generate_reply(
        instructions=int2
    )

if __name__ == "__main__":
    agents.cli.run_app(agents.WorkerOptions(entrypoint_fnc=entrypoint))
