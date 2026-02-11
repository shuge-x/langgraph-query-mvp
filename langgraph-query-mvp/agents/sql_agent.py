from typing import Dict, List
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from models.state import QueryState

# SQL 生成 Prompt
SQL_GENERATION_PROMPT = ChatPromptTemplate.from_template("""
你是一个 SQL 专家，根据用户意图和 Schema 生成准确的 SQL。

用户问题：{user_query}
查询类型：{query_type}
指标：{metrics}
维度：{dimensions}
过滤条件：{filters}
排序：{sort}
限制条数：{limit}

相关表：{tables}
相关字段：{columns}
表关系：{relationships}

请生成 SQL，遵循以下规则：
1. 使用 LEFT JOIN 关联表
2. 添加适当的 WHERE 条件
3. 包含 GROUP BY 和 ORDER BY（如果需要）
4. 添加 LIMIT 限制返回条数
5. 使用 COALESCE 处理 NULL
6. 使用 DATE_TRUNC 处理时间聚合（如果需要趋势查询）
7. 添加 -- 注释说明关键逻辑

只返回 SQL，不要其他内容。

SQL:
""")

def sql_agent(state: QueryState) -> QueryState:
    """SQL 生成智能体"""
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

    intent = state["intent"]

    # 格式化输入
    tables_text = "\n".join([f"- {t}" for t in state["relevant_tables"]])
    columns_text = "\n".join([
        f"- {c['table']}.{c['name']} ({c['data_type']}, {c['description']})"
        for c in state["relevant_columns"]
    ])
    relationships_text = "\n".join([
        f"- {rel['from_table']}.{rel['from_column']} → {rel['to_table']}.{rel['to_column']}"
        for rel in state["table_relationships"]
    ])

    # 调用 LLM
    result = SQL_GENERATION_PROMPT.format(
        user_query=state["user_query"],
        query_type=intent.get("query_type", "filter"),
        metrics=", ".join(intent.get("metrics", [])),
        dimensions=", ".join(intent.get("dimensions", [])),
        filters=str(intent.get("filters", {})),
        sort=str(intent.get("sort", {})),
        limit=intent.get("limit", 10),
        tables=tables_text,
        columns=columns_text,
        relationships=relationships_text
    )
    response = llm.invoke(result)

    # 提取 SQL
    sql = response.content.strip()

    # 清理可能的多余文本
    if "```sql" in sql:
        sql = sql.split("```sql")[1].split("```")[0].strip()
    elif "```" in sql:
        sql = sql.split("```")[1].split("```")[0].strip()

    state["generated_sql"] = sql
    state["sql_explanation"] = response.content
    state["current_step"] = "sql_generator"

    print(f"[SQL Agent] 生成 SQL:\n{sql}")

    return state
