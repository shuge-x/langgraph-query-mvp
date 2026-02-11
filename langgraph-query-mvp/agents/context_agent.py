"""
Context Agent - 上下文管理 Agent
处理多轮对话的上下文信息，包括：
1. 历史对话查询
2. 上下文提取
3. 指代消解
"""

from typing import Dict, Any, Optional
from models.state import QueryState
from models.conversation import ConversationHistory
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
import os


class ContextAgent:
    """上下文管理 Agent"""

    def __init__(self, conversation_history: Optional[ConversationHistory] = None):
        """初始化 Context Agent

        Args:
            conversation_history: 对话历史记录
        """
        self.conversation = conversation_history or ConversationHistory()

        # 初始化 LLM
        self.llm = ChatOpenAI(
            model=os.getenv("OPENAI_MODEL", "zai/GLM-4.7"),
            temperature=0,
            api_key=os.getenv("OPENAI_API_KEY")
        )

        # 上下文提取 Prompt
        self.context_extraction_prompt = ChatPromptTemplate.from_messages([
            ("system", """你是一个上下文分析专家。分析用户的问题，提取相关的上下文信息。

历史对话:
{history_summary}

当前问题: {question}

请分析并输出 JSON 格式：
{{
  "has_reference": boolean,  // 是否引用了历史对话
  "referenced_intent": string|null,  // 引用的意图
  "referenced_dimensions": string[]|null,  // 引用的维度
  "referenced_filters": object|null,  // 继承的过滤条件
  "new_filters": object|null,  // 新增的过滤条件
  "new_dimensions": string[]|null,  // 新增的维度
  "explanation": string  // 理解说明
}}

示例：
用户: "按城市统计用户数量" → 无引用
用户: "上海的" → 引用上一次查询，增加过滤条件 city='上海'
用户: "按年龄分组" → 引用上一次查询，增加维度 'age'
"""),
            ("user", "分析当前问题，提取上下文信息。")
        ])

    async def process(self, state: QueryState) -> QueryState:
        """处理上下文

        Args:
            state: 查询状态

        Returns:
            更新后的状态，包含上下文信息
        """
        # 获取历史上下文
        history_summary = self.conversation.get_context_summary()

        # 如果没有历史，直接返回
        if not history_summary:
            return state

        # 提取相关上下文
        state.context = self.conversation.extract_relevant_context(state.question)

        # 使用 LLM 进行上下文理解
        try:
            context_info = await self._analyze_context(state.question, history_summary)

            if context_info.get("has_reference"):
                # 合并上下文信息
                if context_info.get("referenced_intent"):
                    state.context["last_intent"] = context_info["referenced_intent"]

                if context_info.get("referenced_dimensions"):
                    state.context["last_dimensions"] = context_info["referenced_dimensions"]

                if context_info.get("referenced_filters"):
                    # 合并过滤条件
                    state.context["last_filters"] = {
                        **state.context.get("last_filters", {}),
                        **context_info["referenced_filters"]
                    }

                if context_info.get("new_filters"):
                    state.context["new_filters"] = context_info["new_filters"]

                if context_info.get("new_dimensions"):
                    state.context["new_dimensions"] = context_info["new_dimensions"]

                # 添加说明
                state.context["explanation"] = context_info.get("explanation", "")

        except Exception as e:
            # LLM 调用失败，使用简单的上下文提取
            state.context["error"] = f"上下文分析失败: {str(e)}"

        return state

    async def _analyze_context(self, question: str, history_summary: str) -> Dict[str, Any]:
        """使用 LLM 分析上下文

        Args:
            question: 当前问题
            history_summary: 历史摘要

        Returns:
            上下文信息
        """
        try:
            chain = self.context_extraction_prompt | self.llm
            result = await chain.ainvoke({
                "history_summary": history_summary,
                "question": question
            })

            # 解析 JSON 结果
            import json
            return json.loads(result.content)

        except Exception as e:
            print(f"Context analysis error: {e}")
            return {
                "has_reference": False,
                "explanation": "上下文分析失败，使用简单继承"
            }

    def save_turn(
        self,
        question: str,
        intent: Optional[str] = None,
        metrics: Optional[list] = None,
        dimensions: Optional[list] = None,
        filters: Optional[dict] = None,
        schema: Optional[dict] = None,
        sql: Optional[str] = None,
        result: Optional[list] = None,
        context: Optional[dict] = None
    ) -> None:
        """保存对话轮次

        Args:
            question: 用户问题
            intent: 意图
            metrics: 指标
            dimensions: 维度
            filters: 过滤条件
            schema: Schema
            sql: SQL
            result: 查询结果
            context: 上下文
        """
        self.conversation.add_turn(
            question=question,
            intent=intent,
            metrics=metrics,
            dimensions=dimensions,
            filters=filters,
            schema=schema,
            sql=sql,
            result=result,
            context=context
        )


async def context_agent_node(state: QueryState) -> QueryState:
    """LangGraph 节点函数：Context Agent

    Args:
        state: 查询状态

    Returns:
        更新后的状态
    """
    # 创建或获取对话历史
    # 注意：在实际应用中，应该从全局状态或数据库中获取
    conversation_history = state.context.get("conversation_history") if state.context else None

    # 创建 Context Agent
    agent = ContextAgent(conversation_history)

    # 处理上下文
    updated_state = await agent.process(state)

    # 将 conversation 保存回状态
    updated_state.context["conversation_history"] = agent.conversation

    return updated_state
