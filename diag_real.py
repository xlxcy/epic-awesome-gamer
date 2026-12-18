import asyncio, os, httpx
from google import genai
from google.genai import types
base = os.environ.get("GEMINI_BASE_URL","").rstrip("/")
if base.endswith("/v1"): base=base[:-3]
if not base.endswith("/gemini"): base=base+"/gemini"
orig_send = httpx.AsyncClient.send
async def logged_send(self, request, **kwargs):
    print("REQUEST_URL:", str(request.url)[:150])
    return await orig_send(self, request, **kwargs)
httpx.AsyncClient.send = logged_send
async def main():
    c = genai.Client(api_key=os.environ["GEMINI_API_KEY"], http_options=types.HttpOptions(base_url=base, api_version="v1beta", async_client_args={"transport": httpx.AsyncHTTPTransport(retries=1)}))
    try:
        r = await c.aio.models.generate_content(model="gemini-3.5-flash", contents=[types.Content(role="user",parts=[types.Part.from_text(text="reply OK")])])
        print("SUCCESS:",r.text[:50])
    except Exception as e:
        print("ERROR:",str(e)[:120])
asyncio.run(main())
