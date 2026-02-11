from typing import TypedDict
from langgraph.graph import StateGraph, END
from models.state import QueryState
from agents import intent_agent, schema_agent, sql_agent, executor_agent, context_agent

def create_query_graph():
    """创建 LangGraph 查询图（支持多轮对话）"""
    workflow = StateGraph(QueryState)

    # 添加节点（节点名称不与状态键冲突）
    workflow.add_node("context_agent", context_agent.context_agent_node)
    workflow.add_node("intent_agent", intent_agent.intent_agent)
    workflow.add_node("schema_agent", schema_agent.schema_agent)
    workflow.add_node("sql_generator", sql_agent.sql_agent)
    workflow.add_node("executor_agent", executor_agent.executor_agent)

    # 设置入口（从 Context Agent 开始）
    workflow.set_entry_point("context_agent")

    # 添加边（线性流程，包含上下文处理）
    workflow.add_edge("context_agent", "intent_agent")
    workflow.add_edge("intent_agent", "schema_agent")
    workflow.add_edge("schema_agent", "sql_generator")
    workflow.add_edge("sql_generator", "executor_agent")
    workflow.add_edge("executor_agent", END)

    # 编译图
    return workflow.compile()

# 添加 __init__.py
from agents import intent_agent, schema_agent, sql_agent, executor_agent, context_agent
