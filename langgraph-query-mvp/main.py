import os
from dotenv import load_dotenv
from graph import create_query_graph
from models.state import QueryState

# 加载环境变量
load_dotenv()

# 设置 OpenAI API Key（如果没有设置）
if not os.getenv("OPENAI_API_KEY"):
    print("⚠️  警告: 未设置 OPENAI_API_KEY 环境变量")
    print("请设置: export OPENAI_API_KEY=your_key")
    print("\n如需使用本地模型，请修改 agents/intent_agent.py 和 agents/sql_agent.py")

def run_query(user_query: str, history: list = None):
    """运行智能问数查询"""

    # 初始化状态
    state: QueryState = {
        "user_query": user_query,
        "conversation_history": history or [],
        "intent": None,
        "entities": [],
        "relevant_tables": [],
        "relevant_columns": [],
        "table_relationships": [],
        "generated_sql": "",
        "sql_explanation": "",
        "execution_result": None,
        "execution_time": 0,
        "execution_error": None,
        "final_explanation": "",
        "current_step": ""
    }

    print("\n" + "="*60)
    print(f"📊 用户问题: {user_query}")
    print("="*60 + "\n")

    # 创建并运行图
    graph = create_query_graph()

    try:
        result = graph.invoke(state)

        # 输出结果
        print("\n" + "="*60)
        print("📋 查询结果")
        print("="*60)

        if result["execution_error"]:
            print(f"❌ 执行失败: {result['execution_error']}")
        else:
            results = result["execution_result"]
            print(f"✅ 查询成功，返回 {len(results)} 条记录，耗时 {result['execution_time']}ms\n")

            if results:
                # 打印结果（表格形式）
                headers = results[0].keys()
                print(" | ".join([str(h).ljust(20) for h in headers]))
                print("-" * (22 * len(headers)))
                for row in results:
                    print(" | ".join([str(row.get(h, "")).ljust(20) for h in headers]))

        print("\n" + "="*60)
        print("💡 生成的 SQL")
        print("="*60)
        print(result["generated_sql"])

        print("\n" + "="*60)
        print("🔍 流程信息")
        print("="*60)
        print(f"查询类型: {result['intent']['query_type']}")
        print(f"相关表: {result['relevant_tables']}")
        print(f"实体: {result['entities']}")

        return result

    except Exception as e:
        print(f"\n❌ 流程执行失败: {e}")
        import traceback
        traceback.print_exc()
        return None

if __name__ == "__main__":
    # 测试用例
    test_queries = [
        "统计用户总数",
        "查询订单总金额",
        "按城市统计用户数量",
        "查询最近的订单",
        "统计每个用户的订单数量"
    ]

    print("🚀 LangGraph 智能问数 MVP\n")

    # 运行第一个测试查询
    query = test_queries[0]
    result = run_query(query)

    # 可以继续运行其他查询
    if result and result["execution_error"] is None:
        print("\n✅ MVP 运行成功！可以尝试其他查询:")
        for i, q in enumerate(test_queries[1:], 1):
            print(f"  {i}. {q}")
