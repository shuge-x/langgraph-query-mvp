"""
多轮对话功能测试
测试 Context Agent 和对话历史管理
"""

import pytest
import asyncio
from models.state import QueryState
from models.conversation import ConversationHistory, ConversationTurn
from agents.context_agent import ContextAgent


def test_conversation_history_add_turn():
    """测试添加对话轮次"""
    history = ConversationHistory()

    # 添加第一次对话
    turn1 = history.add_turn(
        question="统计用户总数",
        intent="count",
        metrics=["users"],
        result=[{"count": 5}]
    )

    assert len(history.turns) == 1
    assert turn1.question == "统计用户总数"
    assert turn1.intent == "count"

    # 添加第二次对话
    turn2 = history.add_turn(
        question="上海的",
        intent="count",
        metrics=["users"],
        filters={"city": "上海"},
        result=[{"count": 2}]
    )

    assert len(history.turns) == 2
    assert turn2.question == "上海的"


def test_conversation_history_get_recent():
    """测试获取最近对话"""
    history = ConversationHistory()

    # 添加 5 次对话
    for i in range(5):
        history.add_turn(
            question=f"问题 {i}",
            intent="count"
        )

    # 获取最近 3 次
    recent = history.get_recent_turns(3)
    assert len(recent) == 3
    assert recent[0].question == "问题 2"
    assert recent[1].question == "问题 3"
    assert recent[2].question == "问题 4"


def test_conversation_history_max_turns():
    """测试最大轮次限制"""
    history = ConversationHistory(max_turns=3)

    # 添加 5 次对话
    for i in range(5):
        history.add_turn(
            question=f"问题 {i}",
            intent="count"
        )

    # 应该只保留最近 3 次
    assert len(history.turns) == 3
    assert history.turns[0].question == "问题 2"
    assert history.turns[1].question == "问题 3"
    assert history.turns[2].question == "问题 4"


def test_conversation_history_context_summary():
    """测试上下文摘要"""
    history = ConversationHistory()

    # 添加对话
    history.add_turn(
        question="按城市统计用户数量",
        intent="count",
        metrics=["users"],
        dimensions=["city"],
        result=[
            {"city": "北京", "count": 2},
            {"city": "上海", "count": 3}
        ]
    )

    summary = history.get_context_summary()
    assert "按城市统计用户数量" in summary
    assert "city" in summary


def test_conversation_history_extract_context():
    """测试提取相关上下文"""
    history = ConversationHistory()

    # 添加第一次对话
    history.add_turn(
        question="按城市统计用户数量",
        intent="count",
        metrics=["users"],
        dimensions=["city"]
    )

    # 提取上下文
    context = history.extract_relevant_context("上海的")

    assert "last_intent" in context
    assert "last_dimensions" in context
    assert context["last_intent"] == "count"
    assert "city" in context["last_dimensions"]


@pytest.mark.asyncio
async def test_context_agent_process():
    """测试 Context Agent 处理"""
    history = ConversationHistory()

    # 添加历史对话
    history.add_turn(
        question="按城市统计用户数量",
        intent="count",
        metrics=["users"],
        dimensions=["city"]
    )

    # 创建 Context Agent
    agent = ContextAgent(history)

    # 测试当前问题
    state = QueryState(
        user_query="上海的",
        conversation_history=[]
    )

    # 处理
    result = await agent.process(state)

    # 验证
    assert "context" in result
    assert result["context"] is not None
    print(f"Context: {result['context']}")


@pytest.mark.asyncio
async def test_context_agent_save_turn():
    """测试保存对话轮次"""
    history = ConversationHistory()
    agent = ContextAgent(history)

    # 保存第一次对话
    agent.save_turn(
        question="统计用户总数",
        intent="count",
        metrics=["users"],
        result=[{"count": 5}]
    )

    assert len(history.turns) == 1

    # 保存第二次对话
    agent.save_turn(
        question="上海的",
        intent="count",
        metrics=["users"],
        filters={"city": "上海"},
        result=[{"count": 2}]
    )

    assert len(history.turns) == 2


def test_conversation_history_clear():
    """测试清空对话历史"""
    history = ConversationHistory()

    # 添加对话
    history.add_turn(question="问题 1", intent="count")
    history.add_turn(question="问题 2", intent="count")

    assert len(history.turns) == 2

    # 清空
    history.clear()

    assert len(history.turns) == 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
