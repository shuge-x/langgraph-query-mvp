#!/bin/bash
# =============================================================================
# Git 工作流初始化脚本
# =============================================================================

set -e

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

echo -e "${BLUE}========================================${NC}"
echo -e "${BLUE}  Git 工作流初始化${NC}"
echo -e "${BLUE}========================================${NC}"
echo ""

# 检查是否在 Git 仓库中
if [ ! -d ".git" ]; then
    echo -e "${RED}错误：当前目录不是 Git 仓库${NC}"
    echo -e "${YELLOW}请先运行: git init${NC}"
    exit 1
fi

# 检查现有分支
EXISTING_BRANCHES=$(git branch | grep -E "(main|master|develop)" || true)

if [ -n "$EXISTING_BRANCHES" ]; then
    echo -e "${YELLOW}检测到已有分支：${NC}"
    echo "$EXISTING_BRANCHES"
    echo -e "${YELLOW}是否继续初始化？(y/n)${NC}"
    read -r response
    if [[ ! "$response" =~ ^[Yy]$ ]]; then
        exit 0
    fi
fi

# 获取当前分支
CURRENT_BRANCH=$(git branch --show-current)

echo -e "${BLUE}[1/5] 配置主分支...${NC}"
if [ "$CURRENT_BRANCH" = "master" ]; then
    # 如果当前是 master，重命名为 main
    echo -e "${YELLOW}将 master 重命名为 main...${NC}"
    git branch -m master main
    CURRENT_BRANCH="main"
elif [ "$CURRENT_BRANCH" != "main" ]; then
    # 如果既不是 master 也不是 main，询问
    echo -e "${YELLOW}当前分支: $CURRENT_BRANCH${NC}"
    echo -e "${YELLOW}是否将其设为 main 分支？(y/n)${NC}"
    read -r response
    if [[ "$response" =~ ^[Yy]$ ]]; then
        git branch -m "$CURRENT_BRANCH" main
        CURRENT_BRANCH="main"
    fi
fi

echo -e "${GREEN}✓ 主分支: $CURRENT_BRANCH${NC}"
echo ""

# 切换到主分支并初始化提交（如果有未提交的更改）
if [ -n "$(git status --porcelain)" ]; then
    echo -e "${YELLOW}检测到未提交的更改${NC}"
    echo -e "${YELLOW}是否提交这些更改？(y/n)${NC}"
    read -r response
    if [[ "$response" =~ ^[Yy]$ ]]; then
        echo -e "${YELLOW}请输入初始提交信息：${NC}"
        read -r commit_msg
        if [ -z "$commit_msg" ]; then
            commit_msg="chore: initial commit"
        fi
        git add .
        git commit -m "$commit_msg"
    fi
fi

echo -e "${BLUE}[2/5] 创建 develop 分支...${NC}"
if git show-ref --verify --quiet refs/heads/develop; then
    echo -e "${YELLOW}develop 分支已存在${NC}"
else
    git checkout -b develop
    echo -e "${GREEN}✓ develop 分支创建成功${NC}"
fi
echo ""

echo -e "${BLUE}[3/5] 创建 .gitignore...${NC}"
if [ ! -f ".gitignore" ]; then
    cat > .gitignore << 'EOF'
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual Environment
venv/
ENV/
env/
.venv

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# Environment
.env
.env.local
*.db
*.sqlite

# Logs
*.log

# OS
.DS_Store
Thumbs.db

# OpenClaw
memory/
MEMORY.md (仅在主会话加载)
EOF
    echo -e "${GREEN}✓ .gitignore 创建成功${NC}"
else
    echo -e "${YELLOW}.gitignore 已存在${NC}"
fi
echo ""

echo -e "${BLUE}[4/5] 创建 CHANGELOG.md...${NC}"
if [ ! -f "CHANGELOG.md" ]; then
    cat > CHANGELOG.md << 'EOF'
# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Initial project structure
- Development workflow setup

### Changed
- 

### Fixed
- 

### Removed
-
EOF
    echo -e "${GREEN}✓ CHANGELOG.md 创建成功${NC}"
else
    echo -e "${YELLOW}CHANGELOG.md 已存在${NC}"
fi
echo ""

echo -e "${BLUE}[5/5] 配置 Git 别名...${NC}"
git config --local alias.co checkout
git config --local alias.br branch
git config --local alias.ci commit
git config --local alias.st status
git config --local alias.unstage 'reset HEAD --'
git config --local alias.last 'log -1 HEAD'
git config --local alias.visual 'log --graph --oneline --decorate --all'
echo -e "${GREEN}✓ Git 别名配置完成${NC}"
echo ""

# 显示工作流信息
echo -e "${GREEN}========================================${NC}"
echo -e "${GREEN}  ✓ Git 工作流初始化完成！${NC}"
echo -e "${GREEN}========================================${NC}"
echo ""
echo -e "${BLUE}当前分支结构：${NC}"
echo -e "  ${GREEN}main${NC}     - 主分支（生产环境）"
echo -e "  ${GREEN}develop${NC}  - 开发分支"
echo ""
echo -e "${YELLOW}常用命令：${NC}"
echo -e "  ${BLUE}git co develop${NC}           - 切换到 develop 分支"
echo -e "  ${BLUE}git checkout -b feature/xxx${NC} - 创建功能分支"
echo -e "  ${BLUE}git br${NC}                   - 查看分支"
echo -e "  ${BLUE}git st${NC}                   - 查看状态"
echo ""
echo -e "${YELLOW}工作流提示：${NC}"
echo -e "  1. 新功能：从 develop 创建 feature/* 分支"
echo -e "  2. 开发完成后合并回 develop"
echo -e "  3. 发布时从 develop 创建 release/* 分支"
echo -e "  4. 紧急修复：从 main 创建 hotfix/* 分支"
echo ""
echo -e "${YELLOW}详细文档请查看：DEVELOPMENT_WORKFLOW.md${NC}"
echo ""
