#!/bin/bash
# =============================================================================
# LangGraph 智能问数 MVP - 开发环境启动脚本
# =============================================================================

set -e  # 遇到错误立即退出

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# 项目目录
PROJECT_DIR="/home/node/.openclaw/workspace/langgraph-query-mvp"
cd "$PROJECT_DIR"

echo ""
echo -e "${BLUE}========================================${NC}"
echo -e "${BLUE}  LangGraph 智能问数 MVP${NC}"
echo -e "${BLUE}  开发环境启动脚本${NC}"
echo -e "${BLUE}========================================${NC}"
echo ""

# 检查 Python
echo -e "${YELLOW}[1/6] 检查 Python 环境...${NC}"
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version)
    echo -e "${GREEN}✓ Python 已安装: $PYTHON_VERSION${NC}"
else
    echo -e "${RED}✗ Python 未安装${NC}"
    exit 1
fi

# 检查 pip
echo -e "${YELLOW}[2/6] 检查 pip...${NC}"
export PATH="$HOME/.local/bin:$PATH"
if command -v pip &> /dev/null; then
    PIP_VERSION=$(pip --version)
    echo -e "${GREEN}✓ pip 已安装: $PIP_VERSION${NC}"
else
    echo -e "${RED}✗ pip 未安装${NC}"
    exit 1
fi

# 安装依赖
echo -e "${YELLOW}[3/6] 检查并安装依赖...${NC}"
REQUIRED_PACKAGES="langchain langchain-openai langgraph sqlparse pydantic python-dotenv"
MISSING_PACKAGES=""

for pkg in $REQUIRED_PACKAGES; do
    if ! pip show "$pkg" &> /dev/null; then
        MISSING_PACKAGES="$MISSING_PACKAGES $pkg"
    fi
done

if [ -n "$MISSING_PACKAGES" ]; then
    echo -e "${YELLOW}  缺少依赖: $MISSING_PACKAGES${NC}"
    echo -e "${YELLOW}  正在安装...${NC}"
    pip install --break-system-packages --no-cache-dir -r requirements.txt
    echo -e "${GREEN}✓ 依赖安装完成${NC}"
else
    echo -e "${GREEN}✓ 所有依赖已满足${NC}"
fi

# 设置环境变量
echo -e "${YELLOW}[4/6] 配置环境变量...${NC}"
export PATH="$HOME/.local/bin:$PATH"
export PYTHONPATH="$PROJECT_DIR:$PYTHONPATH"
echo -e "${GREEN}✓ 环境变量已配置${NC}"

# 检查 API Key
echo -e "${YELLOW}[5/6] 检查 API 配置...${NC}"
if [ -n "$OPENAI_API_KEY" ]; then
    echo -e "${GREEN}✓ 使用 OpenAI API${NC}"
else
    echo -e "${GREEN}✓ 使用 zai GLM-4.7 API${NC}"
fi

# 验证模块导入
echo -e "${YELLOW}[6/6] 验证模块导入...${NC}"
python3 -c "
import sys
sys.path.insert(0, '$PROJECT_DIR')

try:
    from models.state import QueryState
    from agents import intent_agent, schema_agent, sql_agent, executor_agent
    from graph import create_query_graph
    print('✓ 所有模块导入成功')
except Exception as e:
    print(f'✗ 模块导入失败: {e}')
    sys.exit(1)
" 2>&1

if [ $? -eq 0 ]; then
    echo -e "${GREEN}✓ 模块验证通过${NC}"
else
    echo -e "${RED}✗ 模块验证失败${NC}"
    exit 1
fi

# 初始化数据库
echo ""
echo -e "${YELLOW}初始化数据库...${NC}"
python3 -c "
import sys
sys.path.insert(0, '$PROJECT_DIR')
from agents.executor_agent import init_database
init_database()
print('✓ 数据库初始化完成')
" 2>&1

# 启动信息
echo ""
echo -e "${GREEN}========================================${NC}"
echo -e "${GREEN}  ✓ 开发环境就绪！${NC}"
echo -e "${GREEN}========================================${NC}"
echo ""
echo -e "${BLUE}项目目录: $PROJECT_DIR${NC}"
echo -e "${BLUE}数据库文件: $PROJECT_DIR/query_mvp.db${NC}"
echo ""
echo -e "${YELLOW}可用命令:${NC}"
echo -e "  ${BLUE}run_simple${NC}    - 运行简单测试"
echo -e "  ${BLUE}run_test${NC}     - 运行完整测试套件"
echo -e "  ${BLUE}test_api${NC}     - 测试 API 连接"
echo -e "  ${BLUE}shell${NC}        - 启动 Python Shell"
echo ""

# 等待用户输入
echo -e "${YELLOW}请输入命令 (或按 Ctrl+C 退出):${NC}"
read -p "> " COMMAND

case "$COMMAND" in
    run_simple)
        echo ""
        echo -e "${BLUE}运行简单测试...${NC}"
        python3 "$PROJECT_DIR/simple_test.py"
        ;;
    run_test)
        echo ""
        echo -e "${BLUE}运行完整测试套件...${NC}"
        python3 "$PROJECT_DIR/test.py"
        ;;
    test_api)
        echo ""
        echo -e "${BLUE}测试 API 连接...${NC}"
        python3 "$PROJECT_DIR/test_api.py"
        ;;
    shell)
        echo ""
        echo -e "${BLUE}启动 Python Shell...${NC}"
        echo -e "${YELLOW}输入: from graph import create_query_graph${NC}"
        python3
        ;;
    *)
        echo -e "${RED}未知命令: $COMMAND${NC}"
        echo -e "${YELLOW}可用命令: run_simple, run_test, test_api, shell${NC}"
        ;;
esac

echo ""
echo -e "${GREEN}完成！${NC}"
