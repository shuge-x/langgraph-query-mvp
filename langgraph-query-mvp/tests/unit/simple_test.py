#!/usr/bin/env python3
"""
简单测试 - 运行一个查询
"""
import sys
sys.path.insert(0, '/home/node/.openclaw/workspace/langgraph-query-mvp')

from graph import create_query_graph
from models.state import QueryState

# 简单测试查询
test_query = "统计用户总数"

# 初始化状态
state: QueryState = {
    "user_query": test_query,
    "conversation_history": [],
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
print(f"📊 测试查询: {test_query}")
print("="*60 + "\n")

# 创建并运行图
try:
    graph = create_query_graph()
    result = graph.invoke(state)

    # 输出结果
    print("\n" + "="*60)
    print("📋 查询结果")
    print("="*60)

    if result.get("execution_error"):
        print(f"❌ 执行失败: {result['execution_error']}")
    else:
        results = result.get("execution_result")
        print(f"✅ 查询成功！")

        if results:
            print(f"返回 {len(results)} 条记录\n")
            for i, row in enumerate(results, 1):
                print(f"  {i}. {row}")

    print("\n" + "="*60)
    print("💡 生成的 SQL")
    print("="*60)
    print(result.get("generated_sql", "无"))

    print("\n" + "="*60)
    print("🔍 流程信息")
    print("="*60)
    intent = result.get("intent", {})
    print(f"查询类型: {intent.get('query_type', '未知')}")
    print(f"相关表: {result.get('relevant_tables', [])}")
    print(f"实体: {result.get('entities', [])}")

    print("\n" + "="*60)
    print("✅ 测试完成！")
    print("="*60)

except Exception as e:
    print(f"\n❌ 测试失败: {e}")
    import traceback
    traceback.print_exc()
