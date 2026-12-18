import asyncio, os, httpx
from google import genai
from google.genai import types
from pydantic import BaseModel

KEY = os.environ["KEY"]
BASE = "https://api.inferera.com"
class Coord(BaseModel):
    x: int
    y: int

async def try_call(label, config):
    transport = httpx.AsyncHTTPTransport(retries=1)
    client = genai.Client(api_key=KEY, http_options=types.HttpOptions(base_url=BASE+"/gemini", async_client_args={'transport':transport}))
    try:
        resp = await client.aio.models.generate_content(model="gemini-3.5-flash", contents=[types.Content(role="user",parts=[types.Part.from_text(text="Give coords")])], config=config)
        print(f"{label}: SUCCESS -> {resp.text[:80]}")
    except Exception as e:
        print(f"{label}: ERROR -> {type(e).__name__} {str(e)[:150]}")

async def main():
    # A: 只有 response_schema
    await try_call("A_schema_only", types.GenerateContentConfig(response_mime_type="application/json", response_schema=Coord))
    # B: schema + media_resolution HIGH  (hcaptcha 实际用的)
    await try_call("B_schema+media_high", types.GenerateContentConfig(response_mime_type="application/json", response_schema=Coord, media_resolution=types.MediaResolution.MEDIA_RESOLUTION_HIGH))
    # C: schema + thinking config
    await try_call("C_schema+thinking", types.GenerateContentConfig(response_mime_type="application/json", response_schema=Coord, thinking_config=types.ThinkingConfig(include_thoughts=False)))

asyncio.run(main())
