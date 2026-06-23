import os
from openai import OpenAI

# 你的配置
API_KEY = "sk-cv3c0g0f4v2lzn48dmeqyupdhks79i0roym3hkvz81l9hc8f"
BASE_URL = "https://api.xiaomimimo.com/v1"

print("🧪 测试 MiMo API 连接...")
print(f"密钥前8位: {API_KEY[:8]}...")
print(f"BASE_URL: {BASE_URL}")

client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

try:
    response = client.chat.completions.create(
        model="mimo-v2.5-pro",
        messages=[
            {"role": "user", "content": "请回复：连接成功"}
        ],
        max_tokens=50
    )
    print("✅ 连接成功！")
    print(f"响应: {response.choices[0].message.content}")
except Exception as e:
    print(f"❌ 连接失败: {e}")
    print("\n可能原因:")
    print("1. API Key 无效或已过期")
    print("2. 网络无法访问 api.xiaomimimo.com")
    print("3. 账户余额不足")