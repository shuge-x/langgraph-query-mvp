#!/bin/bash
# =============================================================================
# LangGraph 智能问数 MVP - 快速验收脚本
# =============================================================================

set -e

PROJECT_DIR="/home/node/.openclaw/workspace/langgraph-query-mvp"
cd "$PROJECT_DIR"

echo ""
echo "=========================================="
echo "  LangGraph 智能问数 MVP - 快速验收"
echo "=========================================="
echo ""

# 导出 PATH
export PATH="$HOME/.local/bin:$PATH"
export PYTHONPATH="$PROJECT_DIR:$PYTHONPATH"

# 测试计数器
PASSED=0
FAILED=0
TOTAL=0

# 测试函数
run_test() {
    local test_name="$1"
    local test_command="$2"
    local expected="$3"
    
    TOTAL=$((TOTAL + 1))
    echo ""
    echo "[$TOTAL] 测试: $test_name"
    
    if eval "$test_command"; then
        echo -e "  ✓ 通过"
        PASSED=$((PASSED + 1))
        return 0
    else
        echo -e "  ✗ 失败"
        FAILED=$((FAILED + 1))
        return 1
    fi
}

# 1. 环境检查
echo ""
echo "========== 1. 环境检查 =========="

run_test "Python 版本" "python3 --version | grep -q '3\\.1'" "Python 3.11+"
run_test "pip 可用" "which pip &> /dev/null" "pip 已安装"
run_test "langgraph 已安装" "pip show langgraph &> /dev/null" "langgraph 已安装"

# 2. 模块导入
echo ""
echo "========== 2. 模块导入 =========="

run_test "state 模块导入" \
    "python3 -c \"from models.state import QueryState\" 2>/dev/null" \
    "导入成功"

run_test "agents 模块导入" \
    "python3 -c \"from agents import intent_agent, schema_agent, sql_agent, executor_agent\" 2>/dev/null" \
    "导入成功"

run_test "graph 模块导入" \
    "python3 -c \"from graph import create_query_graph\" 2>/dev/null" \
    "导入成功"

# 3. API 连接
echo ""
echo "========== 3. API 连接 =========="

run_test "API 调用测试" \
    "python3 test_api.py 2>&1 | grep -q 'API 调用成功'" \
    "API 响应正常"

# 4. 简单查询
echo ""
echo "========== 4. 简单查询 =========="

run_test "简单查询执行" \
    "python3 simple_test.py 2>&1 | grep -q '测试完成'" \
    "查询成功返回结果"

# 5. 数据库
echo ""
echo "========== 5. 数据库 =========="

run_test "数据库文件存在" \
    "[ -f query_mvp.db ]" \
    "数据库文件存在"

# 结果总结
echo ""
echo "=========================================="
echo "  验收结果总结"
echo "=========================================="
echo ""
echo "总测试数: $TOTAL"
echo "通过: $PASSED"
echo "失败: $FAILED"
echo ""

if [ $FAILED -eq 0 ]; then
    echo -e "  ✓ 所有测试通过！验收成功。"
    exit 0
else
    PASS_RATE=$((PASSED * 100 / TOTAL))
    echo -e "  通过率: $PASS_RATE%"
    echo -e "  ✗ 有 $FAILED 个测试失败"
    echo ""
    echo "请检查日志，或参考 ACCEPTANCE_MANUAL.md 进行详细验收。"
    exit 1
fi
