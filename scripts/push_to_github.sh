#!/bin/bash
# =============================================================================
# 推送到 GitHub 脚本
# =============================================================================

set -e

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

echo -e "${BLUE}========================================${NC}"
echo -e "${BLUE}  推送到 GitHub${NC}"
echo -e "${BLUE}========================================${NC}"
echo ""

# 检查是否在 Git 仓库中
if [ ! -d ".git" ]; then
    echo -e "${RED}错误：当前目录不是 Git 仓库${NC}"
    exit 1
fi

# 检查是否有更改
if [ -z "$(git status --porcelain)" ]; then
    echo -e "${YELLOW}没有需要提交的更改${NC}"
    read -p "是否仍然推送？(y/n): " push_choice
    if [[ ! "$push_choice" =~ ^[Yy]$ ]]; then
        exit 0
    fi
fi

# 提交更改
if [ -n "$(git status --porcelain)" ]; then
    echo -e "${YELLOW}检测到未提交的更改${NC}"
    git status --short
    echo ""
    
    read -p "请输入提交信息（默认: ci: add GitHub Actions workflow）: " commit_msg
    commit_msg=${commit_msg:-"ci: add GitHub Actions workflow"}
    
    git add .
    git commit -m "$commit_msg"
    echo -e "${GREEN}✓ 提交成功${NC}"
fi

# 检查远程仓库
if ! git remote | grep -q "^origin$"; then
    echo -e "${YELLOW}未配置远程仓库${NC}"
    echo ""
    echo -e "${BLUE}请按照以下步骤配置：${NC}"
    echo ""
    echo "1. 在 GitHub 上创建新仓库"
    echo "2. 运行以下命令添加远程仓库："
    echo "   ${GREEN}git remote add origin https://github.com/你的用户名/你的仓库名.git${NC}"
    echo ""
    
    read -p "请输入你的 GitHub 仓库 URL: " repo_url
    
    if [ -n "$repo_url" ]; then
        git remote add origin "$repo_url"
        echo -e "${GREEN}✓ 远程仓库已添加${NC}"
    else
        echo -e "${RED}未提供仓库 URL，退出${NC}"
        exit 1
    fi
fi

# 推送分支
current_branch=$(git branch --show-current)

echo -e "${BLUE}当前分支: $current_branch${NC}"
echo ""

read -p "是否推送到远程仓库？(y/n): " push_choice

if [[ "$push_choice" =~ ^[Yy]$ ]]; then
    echo -e "${YELLOW}推送到 origin/$current_branch...${NC}"
    
    if git push -u origin "$current_branch"; then
        echo -e "${GREEN}✓ 推送成功！${NC}"
        echo ""
        echo -e "${BLUE}下一步：${NC}"
        echo "  1. 访问 GitHub 查看你的仓库"
        echo "  2. GitHub Actions 会自动运行 CI/CD 流水线"
        echo "  3. 查看 Actions 标签页查看构建状态"
        echo ""
        echo -e "${BLUE}CI/CD 工作流：${NC}"
        echo "  - ${GREEN}Test Workflow${NC} - 运行测试"
        echo "  - ${GREEN}CI/CD Pipeline${NC} - 完整的 CI/CD 流程"
    else
        echo -e "${RED}✗ 推送失败${NC}"
        echo -e "${YELLOW}可能需要配置 GitHub 认证${NC}"
        echo ""
        echo -e "${BLUE}GitHub 认证方法：${NC}"
        echo "  1. Personal Access Token: https://github.com/settings/tokens"
        echo "  2. SSH Key: ssh-keygen -t ed25519 -C \"your_email@example.com\""
        exit 1
    fi
else
    echo -e "${YELLOW}已取消推送${NC}"
fi

echo ""
