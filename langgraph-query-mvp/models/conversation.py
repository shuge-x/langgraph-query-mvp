"""
对话历史管理模块
支持多轮对话的上下文管理
"""

from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field
from datetime import datetime
import uuid


class ConversationTurn(BaseModel):
    """单次对话记录"""

    turn_id: str = Field(default_factory=lambda: str(uuid.uuid4()), description="对话轮次 ID")
    timestamp: datetime = Field(default_factory=datetime.now, description="时间戳")
    question: str = Field(description="用户问题")
    intent: Optional[str] = Field(default=None, description="意图")
    metrics: Optional[List[str]] = Field(default=None, description="指标字段")
    dimensions: Optional[List[str]] = Field(default=None, description="维度字段")
    filters: Optional[Dict[str, Any]] = Field(default=None, description="过滤条件")
    schema: Optional[Dict[str, Any]] = Field(default=None, description="Schema")
    sql: Optional[str] = Field(default=None, description="生成的 SQL")
    result: Optional[List[Dict[str, Any]]] = Field(default=None, description="查询结果")
    context: Optional[Dict[str, Any]] = Field(default=None, description="上下文")


class ConversationHistory(BaseModel):
    """对话历史管理"""

    conversation_id: str = Field(default_factory=lambda: str(uuid.uuid4()), description="对话 ID")
    turns: List[ConversationTurn] = Field(default_factory=list, description="对话轮次列表")
    max_turns: int = Field(default=10, description="最大轮次")

    def add_turn(
        self,
        question: str,
        intent: Optional[str] = None,
        metrics: Optional[List[str]] = None,
        dimensions: Optional[List[str]] = None,
        filters: Optional[Dict[str, Any]] = None,
        schema: Optional[Dict[str, Any]] = None,
        sql: Optional[str] = None,
        result: Optional[List[Dict[str, Any]]] = None,
        context: Optional[Dict[str, Any]] = None
    ) -> ConversationTurn:
        """添加对话轮次"""
        turn = ConversationTurn(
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
        self.turns.append(turn)

        # 限制最大轮次
        if len(self.turns) > self.max_turns:
            self.turns = self.turns[-self.max_turns:]

        return turn

    def get_recent_turns(self, count: int = 3) -> List[ConversationTurn]:
        """获取最近的对话轮次"""
        return self.turns[-count:] if self.turns else []

    def get_last_turn(self) -> Optional[ConversationTurn]:
        """获取最后一次对话"""
        return self.turns[-1] if self.turns else None

    def get_context_summary(self, max_turns: int = 3) -> str:
        """获取上下文摘要（用于 Prompt）"""
        if not self.turns:
            return ""

        recent_turns = self.get_recent_turns(max_turns)
        summary_lines = []

        for i, turn in enumerate(recent_turns, 1):
            summary_lines.append(f"[对话 {i}]")
            summary_lines.append(f"用户问题: {turn.question}")

            if turn.intent:
                summary_lines.append(f"意图: {turn.intent}")

            if turn.metrics:
                summary_lines.append(f"指标: {', '.join(turn.metrics)}")

            if turn.dimensions:
                summary_lines.append(f"维度: {', '.join(turn.dimensions)}")

            if turn.filters:
                summary_lines.append(f"过滤条件: {turn.filters}")

            if turn.context:
                summary_lines.append(f"上下文: {turn.context}")

            summary_lines.append("")

        return "\n".join(summary_lines)

    def extract_relevant_context(self, current_question: str) -> Dict[str, Any]:
        """提取与当前问题相关的上下文"""
        context = {}

        if not self.turns:
            return context

        last_turn = self.get_last_turn()
        if not last_turn:
            return context

        # 继承上一次的意图、维度、指标
        if last_turn.intent:
            context["last_intent"] = last_turn.intent

        if last_turn.dimensions:
            context["last_dimensions"] = last_turn.dimensions

        if last_turn.metrics:
            context["last_metrics"] = last_turn.metrics

        if last_turn.filters:
            context["last_filters"] = last_turn.filters

        if last_turn.schema:
            context["last_schema"] = last_turn.schema

        return context

    def clear(self) -> None:
        """清空对话历史"""
        self.turns = []
