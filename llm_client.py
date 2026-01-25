from dotenv import load_dotenv
from openai import OpenAI
import os, re

load_dotenv()
HF_TOKEN = os.getenv("HF_TOKEN")

client = OpenAI(
    base_url = "https://router.huggingface.co/v1",
    api_key = HF_TOKEN,
)

# def strip_think_block(text):
#     return re.sub(r"<tool_call>.*?<tool_call>", "", text, flags=re.DOTALL | re.IGNORECASE).strip()

def llm_answer(prompt):
    messages = [
        {"role": "user", "content": prompt}
    ]
    response = client.chat.completions.create(
        model="deepseek-ai/DeepSeek-R1-Distill-Qwen-7B",
        messages=messages,
        # max_tokens=512,
        temperature=0.7,
    )
    raw = response.choices[0].message.content
    # return strip_think_block(raw)
    return raw