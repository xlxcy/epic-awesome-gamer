import asyncio, os, httpx, base64
from google import genai
from google.genai import types
from pydantic import BaseModel
KEY=os.environ["KEY"]; BASE="https://api.inferera.com"
class Coord(BaseModel):
    x: int
    y: int
# 1x1 red png
PNG=base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8DwHwAFAAH/q842iQAAAABJRU5ErkJggg==")
async def main():
    transport=httpx.AsyncHTTPTransport(retries=1)
    client=genai.Client(api_key=KEY,http_options=types.HttpOptions(base_url=BASE+"/gemini",async_client_args={'transport':transport}))
    # 用 from_bytes（真实图片内联），模拟补丁替换后的效果
    parts=[types.Part.from_bytes(data=PNG,mime_type="image/png"),types.Part.from_text(text="What color? give coord x,y")]
    contents=[types.Content(role="user",parts=parts)]
    cfg=types.GenerateContentConfig(response_mime_type="application/json",response_schema=Coord,media_resolution=types.MediaResolution.MEDIA_RESOLUTION_HIGH)
    try:
        resp=await client.aio.models.generate_content(model="gemini-3.5-flash",contents=contents,config=cfg)
        print("IMG_SUCCESS:",resp.text[:100])
    except Exception as e:
        print("IMG_ERROR:",type(e).__name__,str(e)[:200])
asyncio.run(main())
