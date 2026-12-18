import asyncio, os, sys
from google import genai
from google.genai import types
base = os.environ.get("GEMINI_BASE_URL","").rstrip("/")
if base.endswith("/v1"): base = base[:-3]
if not base.endswith("/gemini"): base = base + "/gemini"
print("PATCHED_BASE:", base)
# 复刻项目补丁：劫持 genai.Client.__init__
orig_init = genai.Client.__init__
def new_init(self, *args, **kwargs):
    kwargs["api_key"] = os.environ["GEMINI_API_KEY"]
    import httpx
    kwargs["http_options"] = types.HttpOptions(base_url=base, async_client_args={"transport": httpx.AsyncHTTPTransport(retries=3)})
    print("PATCH_APPLIED")
    orig_init(self, *args, **kwargs)
genai.Client.__init__ = new_init
async def main():
    c = genai.Client(api_key="x")
    try:
        r = await c.aio.models.generate_content(model="gemini-3.5-flash", contents=[types.Content(role="user", parts=[types.Part.from_text(text="reply OK")])])
        print("DIRECT_SUCCESS:", r.text[:60])
    except Exception as e:
        print("DIRECT_ERROR:", str(e)[:200])
asyncio.run(main())
