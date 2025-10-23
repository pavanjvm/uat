import os
import httpx
from tenacity import retry, stop_after_attempt, wait_exponential
from dotenv import load_dotenv
import asyncio
import json
load_dotenv()
JWT_TOKEN = os.environ.get("JWT_COOKIE")
API_BASE = os.environ.get("API_BASE")  # or however you store the JWT

# retry for transient network issues
@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=10))
async def create_session(prompt: str, timeout=30.0):
    files = {
        "body": (None, json.dumps({"message": prompt}), "text/plain")
    }
    headers = {"cookie": JWT_TOKEN}
    async with httpx.AsyncClient(timeout=timeout) as client:
        resp = await client.post(
            f"{API_BASE}/session", 
            files=files,
            headers=headers
        )
        resp.raise_for_status()
        data = resp.json()
        return data["data"]

@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=10))
async def stream_response(session_id: str, timeout=None):
    """
    Step 2: Stream the response using the session_id
    """
    headers = {"Cookie": JWT_TOKEN}
    url = f"{API_BASE}/{session_id}"
    
    complete_message = []
    current_event = None
    references = None
    questions = None
    response_time = None
    
    async with httpx.AsyncClient(timeout=timeout) as client:
        async with client.stream("GET", url, headers=headers) as resp:
            resp.raise_for_status()
            
            async for line in resp.aiter_lines():
                if not line.strip():
                    continue
                
                # Parse SSE format
                if line.startswith("event:"):
                    current_event = line.split(":", 1)[1].strip()
                
                elif line.startswith("data:"):
                    data_str = line.split(":", 1)[1].strip()
                    
                    # Handle message content (the actual AI response)
                    if current_event == "message":
                        try:
                            msg_data = json.loads(data_str)
                            content = msg_data.get("content", "")
                            complete_message.append(content)
                        except json.JSONDecodeError:
                            pass
                    
                    # Handle metadata events
                    elif current_event == "response-time":
                        response_time = data_str
                    
                    elif current_event == "references":
                        try:
                            references = json.loads(data_str) if data_str != "undefined" else None
                        except:
                            pass
                    
                    elif current_event == "questions":
                        try:
                            questions = json.loads(data_str)
                        except:
                            pass
        
        final_message = "".join(complete_message)
        
        return {
            "message": final_message,
            "response_time": response_time
            # "references": references,
            # "questions": questions
        }

        
# async def orch():
#     session = await create_session("Explain how to profile an inbound lead based on website traffic and company size.",30.0)
#     print(session,"is the session id")
#     response = await stream_response(session)
#     print(response)

# asyncio.run(orch())
