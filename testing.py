npmimport requests
import json

print("1. Script started")

# 配置信息
api_key = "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"  # 请替换为你的真实API密钥
api_url = "https://openrouter.ai/api/v1/chat/completions"

print("2. Configuration loaded")

# 请求头
headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

print("3. Headers created")

# 请求体 - 使用一个不同的模型
payload = {
    "model": "openai/gpt-3.5-turbo",  # 使用更可靠的模型
    "messages": [
        {"role": "user", "content": "Hello, just say hi to test."}
    ]
}

print("4. Payload created")

# 发送请求
try:
    print("5. Sending request...")
    response = requests.post(api_url, headers=headers, data=json.dumps(payload), timeout=30)
    print(f"6. 请求成功! 状态码: {response.status_code}")
    print(f"7. 响应内容: {response.text}")
except Exception as e:
    print(f"8. 请求异常: {e}")

print("9. Script ended")
