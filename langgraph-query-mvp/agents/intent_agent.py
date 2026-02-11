from typing import Dict, List
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from models.state import QueryState

# 意图分析 Prompt
INTENT_PROMPT = ChatPromptTemplate.from_template("""
你是一个智能问数系统的意图分析专家。

用户问题：{query}

对话历史：
{history}

请分析用户意图，提取以下信息（JSON 格式）：
{{
  "query_type": "count|sum|avg|trend|rank|filter|comparison",
  "metrics": ["指标1", "指标2"],
  "dimensions": ["维度1", "维度2"],
  "filters": {{
    "time_range": "最近7天|本月|本年|自定义",
    "conditions": [{{"field": "字段", "operator": ">", "value": "值"}}]
  }},
  "sort": {{"field": "字段", "order": "desc"}},
  "limit": 10
}}

规则：
- query_type 必须是以下之一：count（计数）、sum（求和）、avg（平均）、trend（趋势）、rank（排名）、filter（筛选）、comparison（对比）
- metrics 是需要计算的指标（字段）
- dimensions 是分组维度
- filters 包含时间范围和条件
- sort 和 limit 是可选的

只返回 JSON，不要其他内容。
""")

def intent_agent(state: QueryState) -> QueryState:
    """意图分析智能体"""
    import os

    # 使用智谱 GLM-4.7（如果未设置 OPENAI_API_KEY）
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        # 使用 zai 的 GLM-4.7
        llm = ChatOpenAI(
            base_url="https://open.bigmodel.cn/api/coding/paas/v4",
            api_key="b9fb87d498f542c19f7f62b9d8c35668.KwIyNfIq2EAkrSob",
            model="GLM-4.7",
            temperature=0.1
        )
    else:
        llm = ChatOpenAI(
            model="gpt-4",
            temperature=0.1
        )

    # 格式化对话历史
    history_text = "\n".join([
        f"{msg['role']}: {msg['content']}"
        for msg in state.get("conversation_history", [])
    ])

    # 调用 LLM
    result = INTENT_PROMPT.format(
        query=state["user_query"],
        history=history_text
    )
    response = llm.invoke(result)

    # 解析 JSON
    import json
    try:
        intent_data = json.loads(response.content.strip())
    except json.JSONDecodeError:
        # 失败时使用默认值
        intent_data = {
            "query_type": "filter",
            "metrics": [],
            "dimensions": [],
            "filters": {},
            "limit": 10
        }

    # 提取实体（关键词）
    entities = []
    entities.extend(intent_data.get("metrics", []))
    entities.extend(intent_data.get("dimensions", []))

    state["intent"] = intent_data
    state["entities"] = entities
    state["current_step"] = "intent"

    print(f"[Intent Agent] 分析完成: {intent_data['query_type']}, 实体: {entities}")

    return state
