import os
from typing import List

from dotenv import load_dotenv
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from sse_starlette.sse import ServerSentEvent, EventSourceResponse
from openai import AsyncOpenAI, DefaultAioHttpClient
from pydantic import BaseModel

load_dotenv()

app = FastAPI()

client = AsyncOpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    http_client=DefaultAioHttpClient(),
)

class Message(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    messages: List[Message]

async def stream_completion(request: Request, messages: list):
    stream = await client.chat.completions.create(
        model="gemini-2.5-flash-lite",
        messages=messages,
        stream=True
    )
    async for chunk in stream:
        # If client closes connection, stop sending events
        if await request.is_disconnected():
            break
        # Send the chunk to the client
        yield ServerSentEvent(chunk.model_dump_json())
        # Send [DONE] event if the chunk is the last one
        if chunk.choices[0].delta.content is None:
            yield ServerSentEvent('[DONE]')

@app.get('/')
async def get_chat_ui():
    """Serve the chat UI"""
    try:
        with open('static/index.html', 'r', encoding='utf-8') as f:
            return HTMLResponse(content=f.read())
    except FileNotFoundError:
        return HTMLResponse(content="<h1>Chat UI not found</h1>", status_code=404)

@app.post('/chat')
async def chat_stream(request: Request, chat_request: ChatRequest):
    """Handle chat requests with streaming response"""
    messages = [msg.dict() for msg in chat_request.messages]
    return EventSourceResponse(stream_completion(request, messages), media_type="text/event-stream")