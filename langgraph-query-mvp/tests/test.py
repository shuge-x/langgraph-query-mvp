"""
测试脚本 - 运行多个查询测试智能问数能力
"""
from main import run_query

def test_all_queries():
    """运行所有测试查询"""
    test_cases = [
        {
            "query": "统计用户总数",
            "expected": "COUNT(*)",
            "description": "简单计数查询"
        },
        {
            "query": "查询订单总金额",
            "expected": "SUM(amount)",
            "description": "聚合查询"
        },
        {
            "query": "按城市统计用户数量",
            "expected": "GROUP BY city",
            "description": "分组聚合"
        },
        {
            "query": "查询最近的5个订单",
            "expected": "ORDER BY created_at DESC LIMIT 5",
            "description": "排序和限制"
        },
        {
            "query": "统计每个用户的订单数量",
            "expected": "JOIN orders GROUP BY user_id",
            "description": "多表关联查询"
        },
        {
            "query": "查询北京用户的订单",
            "expected": "WHERE city = '北京'",
            "description": "条件筛选"
        },
        {
            "query": "查询完成状态的订单总金额",
            "expected": "WHERE status = 'completed' AND SUM(amount)",
            "description": "复杂条件+聚合"
        }
    ]

    print("\n" + "="*70)
    print("🧪 开始运行测试套件")
    print("="*70 + "\n")

    results = []

    for i, test_case in enumerate(test_cases, 1):
        print(f"\n【测试 {i}/{len(test_cases)}】{test_case['description']}")
        print(f"查询: {test_case['query']}")
        print(f"预期包含: {test_case['expected']}")

        result = run_query(test_case['query'])

        # 评估结果
        success = (
            result is not None
            and result['execution_error'] is None
            and result['execution_result'] is not None
        )

        results.append({
            "index": i,
            "query": test_case['query'],
            "description": test_case['description'],
            "success": success
        })

        print(f"\n{'✅ 通过' if success else '❌ 失败'}")

    # 输出测试总结
    print("\n" + "="*70)
    print("📊 测试总结")
    print("="*70)

    passed = sum(1 for r in results if r['success'])
    total = len(results)

    print(f"通过: {passed}/{total} ({passed/total*100:.1f}%)")

    for r in results:
        status = "✅" if r['success'] else "❌"
        print(f"{status} [{r['index']}] {r['description']}")

    print("\n" + "="*70)

if __name__ == "__main__":
    test_all_queries()
