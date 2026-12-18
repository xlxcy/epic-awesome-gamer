import asyncio, os, json, httpx
from google import genai
from google.genai import types

KEY = os.environ["KEY"]
BASE = "https://api.inferera.com"

async def main():
    # 复刻项目补丁：base_url 去掉/v1，加/gemini，强制 httpx
    base = BASE.rstrip('/')
    if base.endswith('/v1'): base = base[:-3]
    if not base.endswith('/gemini'): base = f"{base}/gemini"
    print("FINAL_BASE_URL:", base)
    transport = httpx.AsyncHTTPTransport(retries=2)
    client = genai.Client(
        api_key=KEY,
        http_options=types.HttpOptions(base_url=base, async_client_args={'transport': transport}),
    )
    print("SDK resolved base:", client._api_client._http_options.base_url)
    try:
        resp = await client.aio.models.generate_content(
            model="gemini-3.5-flash",
            contents=[types.Content(role="user", parts=[types.Part.from_text(text="reply OK")])],
        )
        print("SUCCESS:", resp.text[:100])
    except Exception as e:
        print("ERROR:", type(e).__name__, str(e)[:400])

asyncio.run(main())
