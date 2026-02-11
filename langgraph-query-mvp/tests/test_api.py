#!/usr/bin/env python3
"""测试 API 连接"""
import sys
sys.path.insert(0, '/home/node/.openclaw/workspace/langgraph-query-mvp')

from langchain_openai import ChatOpenAI
import os

print("开始测试 API 连接...\n")

# 使用 zai 的 GLM-4.7
llm = ChatOpenAI(
    base_url="https://open.bigmodel.cn/api/coding/paas/v4",
    api_key="b9fb87d498f542c19f7f62b9d8c35668.KwIyNfIq2EAkrSob",
    model="GLM-4.7",
    temperature=0.1
)

print(f"Model: GLM-4.7")

# 简单测试
test_prompt = "你好，请用一句话介绍你自己。"

print(f"\n发送测试请求: {test_prompt}\n")

try:
    import time
    start = time.time()
    
    response = llm.invoke(test_prompt)
    
    elapsed = time.time() - start
    print(f"✅ API 调用成功！")
    print(f"耗时: {elapsed:.2f}秒")
    print(f"响应: {response.content[:200]}")
    
except Exception as e:
    print(f"❌ API 调用失败: {e}")
    import traceback
    traceback.print_exc()
