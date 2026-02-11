#!/bin/bash
# =============================================================================
# Git 提交信息检查脚本
# 验证提交信息是否符合 Conventional Commits 规范
# =============================================================================

# 提交信息文件路径
COMMIT_MSG_FILE=$1

# 允许的提交类型
ALLOWED_TYPES="feat|fix|docs|style|refactor|perf|test|chore|revert"

# 读取提交信息（排除注释行）
COMMIT_MSG=$(grep -v '^#' "$COMMIT_MSG_FILE" | head -n 1)

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

# 检查提交信息格式
if ! echo "$COMMIT_MSG" | grep -qE "^($ALLOWED_TYPES)(\(.+\))?: .{1,}"; then
    echo -e "${RED}========================================${NC}"
    echo -e "${RED}提交信息格式错误！${NC}"
    echo -e "${RED}========================================${NC}"
    echo ""
    echo -e "${YELLOW}当前提交信息：${NC}"
    echo "  $COMMIT_MSG"
    echo ""
    echo -e "${YELLOW}正确格式：${NC}"
    echo "  <type>(<scope>): <subject>"
    echo ""
    echo -e "${YELLOW}类型说明：${NC}"
    echo "  ${GREEN}feat${NC}     - 新功能"
    echo "  ${GREEN}fix${NC}      - Bug 修复"
    echo "  ${GREEN}docs${NC}     - 文档更新"
    echo "  ${GREEN}style${NC}    - 代码格式（不影响功能）"
    echo "  ${GREEN}refactor${NC} - 重构"
    echo "  ${GREEN}perf${NC}     - 性能优化"
    echo "  ${GREEN}test${NC}     - 测试相关"
    echo "  ${GREEN}chore${NC}    - 构建/工具"
    echo "  ${GREEN}revert${NC}   - 回滚提交"
    echo ""
    echo -e "${YELLOW}示例：${NC}"
    echo "  ${GREEN}feat(user): add user login functionality${NC}"
    echo "  ${GREEN}fix(auth): resolve token expiration issue${NC}"
    echo "  ${GREEN}docs(readme): update installation instructions${NC}"
    echo ""
    echo -e "${YELLOW}详细文档：DEVELOPMENT_WORKFLOW.md${NC}"
    exit 1
fi

# 提取类型
TYPE=$(echo "$COMMIT_MSG" | sed -E 's/^('"$ALLOWED_TYPES"').*/\1/')

# 提取标题（去除类型和作用域）
SUBJECT=$(echo "$COMMIT_MSG" | sed -E 's/^('"$ALLOWED_TYPES"')(\(.+\))?: //')

# 检查标题长度（建议不超过 72 字符）
if [ ${#SUBJECT} -gt 72 ]; then
    echo -e "${YELLOW}警告：标题过长（${#SUBJECT} 字符，建议不超过 72）${NC}"
    echo -e "  当前: $SUBJECT"
fi

# 检查是否以大写开头（可选）
if [[ ! "$SUBJECT" =~ ^[A-Z].* ]]; then
    echo -e "${YELLOW}提示：建议标题首字母大写${NC}"
fi

# 检查是否以句号结尾（不应该）
if [[ "$SUBJECT" =~ \.$ ]]; then
    echo -e "${YELLOW}提示：标题不应以句号结尾${NC}"
fi

echo -e "${GREEN}✓ 提交信息格式正确${NC}"
exit 0
