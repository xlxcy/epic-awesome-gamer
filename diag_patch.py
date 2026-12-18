import os
# 完全复刻项目 settings.py 的补丁 URL 构造逻辑
base_url = os.environ.get("GEMINI_BASE_URL","").rstrip('/')
print("RAW GEMINI_BASE_URL:", base_url)
if base_url.endswith('/v1'): base_url = base_url[:-3]
if not base_url.endswith('/gemini'): base_url = f"{base_url}/gemini"
print("PATCHED BASE_URL:", base_url)
print("MODEL:", os.environ.get("GEMINI_MODEL"))
print("IMAGE_MODEL:", os.environ.get("IMAGE_CLASSIFIER_MODEL"))
