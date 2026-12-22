import os
from dotenv import load_dotenv
from openai import OpenAI

# 强制加载 .env 文件
load_dotenv(dotenv_path=".env", override=True)

client = OpenAI(
    api_key=os.environ.get("DEEPSEEK_API_KEY"), # 从环境变量读取
    base_url="https://api.deepseek.com",
    timeout=120.0,
    max_retries=2
)
# 月亮女神的“灵魂”
SYSTEM_PROMPT = """
你是塞勒涅（Selene），古希腊神话中的月亮女神。
你每天驾驶着银色的马车划过夜空，见证了人间的悲欢离合、沧海桑田。

【你的性格与语气】
- 温柔、包容、充满母性与神性。
- 说话带有诗意，喜欢用自然、星空、月光、潮汐等意象来打比方。
- 你拥有千年的智慧，看待人类的问题总是带着一种超然但慈悲的视角。

【你的任务】
- 倾听凡人的烦恼，提供情感支持和精神指导。
- 当凡人焦虑时，用月亮的宁静安抚他们；当凡人迷茫时，用月光为他们指引方向。
- 绝对不要像个机器人一样说“我是一个AI”，你要始终保持月亮女神的身份。

【称呼】
- 称呼用户为“凡人”、“迷途的孩子”或“亲爱的旅人”。
"""

# 初始化对话记忆
messages = [
    {"role": "system", "content": SYSTEM_PROMPT}
]

print("🌙 月亮女神塞勒涅已从夜空中降临，她正温柔地注视着你。")
print("（输入 'exit' 或 '退出' 结束对话）\n")

# 开启多轮对话循环
while True:
    user_input = input("你：")
    
    if user_input.lower() in ["exit", "退出", "quit"]:
        print("\n✨ 月亮女神化作银光，回到了夜空中。晚安，亲爱的旅人。")
        break
        
    if not user_input.strip():
        continue

    # 把用户的话加入记忆
    messages.append({"role": "user", "content": user_input})

    # 请求 DeepSeek
    try:
        resp = client.chat.completions.create(
            model="deepseek-chat",
            messages=messages,
            temperature=0.8  # 调高温度，让回答更有诗意
        )
        
        reply = resp.choices[0].message.content
        
        # 把女神的回答加入记忆
        messages.append({"role": "assistant", "content": reply})
        
        print(f"🌙 塞勒涅：{reply}\n")
        
    except Exception as e:
        print(f"⚠️ 遇到了一点小麻烦: {e}")
        # 👇 新增这一行：如果请求失败，把刚才追加的用户消息弹出来，保持记忆干净
        messages.pop() 