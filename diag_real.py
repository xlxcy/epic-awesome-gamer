import asyncio, os, sys
from google import genai
from google.genai import types
sys.path.insert(0, "app")
import settings as st
print("SETTINGS_BASE:", st.settings.GEMINI_BASE_URL)
async def main():
    c = genai.Client(api_key=st.settings.GEMINI_API_KEY.get_secret_value())
    try:
        r = await c.aio.models.generate_content(model="gemini-3.5-flash", contents=[types.Content(role="user", parts=[types.Part.from_text(text="reply OK")])])
        print("DIRECT_SUCCESS:", r.text[:60])
    except Exception as e:
        print("DIRECT_ERROR:", str(e)[:200])
asyncio.run(main())
