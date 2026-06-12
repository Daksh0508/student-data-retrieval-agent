import os
import sys
from dotenv import load_dotenv
import json
from fastapi.responses import StreamingResponse

load_dotenv()

from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from agents.data_loader.agent import data_loader_agent


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

session_service = InMemorySessionService()

runner = Runner(
    app_name="student_app",
    agent=data_loader_agent,
    session_service=session_service,
)


class Query(BaseModel):
    message: str




@app.post("/query")
async def query(data: Query):
    # Create an internal generator function to yield chunks of data
    async def event_generator():
        try:
            user_id = "web_user"

            # 1. Initialize session[cite: 3]
            session = await session_service.create_session(
                app_name="student_app",
                user_id=user_id,
            )

            content = types.Content(
                role="user",
                parts=[types.Part(text=data.message)]
            ) # cite: 3

            # 2. Yield the initialization log IMMEDIATELY to the browser
            yield json.dumps({"type": "log", "message": "⚙️ Initializing Root Agent execution workflow..."}) + "\n"

            final_text = ""
            sub_agents_triggered = False

            # 3. Stream from the Google ADK runner[cite: 3]
            async for event in runner.run_async(
                user_id=user_id,
                session_id=session.id,
                new_message=content,
            ): # cite: 3
                print("ADK Event:", event)

                # Send the "processing" log the moment the ADK loop starts moving
                if not sub_agents_triggered:
                    yield json.dumps({"type": "log", "message": "🔄 Sub-agents (loader, reviewer, presenter) are processing your request..."}) + "\n"
                    sub_agents_triggered = True

                # Process text compilation[cite: 3]
                if hasattr(event, "content") and event.content and event.content.parts:
                    for part in event.content.parts:
                        if getattr(part, "text", None):
                            final_text = part.text # cite: 3

            # 4. Yield the final completion logs and the actual agent payload
            yield json.dumps({"type": "log", "message": "✅ Processing complete! Rendering response canvas."}) + "\n"
            yield json.dumps({"type": "response", "output": final_text}) + "\n"

        except Exception as e:
            import traceback
            traceback.print_exc()
            yield json.dumps({"type": "log", "message": f"❌ Backend Error: {str(e)}"}) + "\n"

    # Return a streaming response instead of a standard dictionary
    return StreamingResponse(event_generator(), media_type="application/x-ndjson")