#!/bin/bash
# =============================================================================
# Python 项目初始化脚本
# 创建标准项目结构和模板文件
# =============================================================================

set -e

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

# 项目名称
PROJECT_NAME=${1:-"my-project"}

echo -e "${BLUE}========================================${NC}"
echo -e "${BLUE}  Python 项目初始化${NC}"
echo -e "${BLUE}========================================${NC}"
echo ""
echo -e "${YELLOW}项目名称: $PROJECT_NAME${NC}"
echo ""

# 创建项目目录
echo -e "${BLUE}[1/8] 创建项目目录...${NC}"
mkdir -p "$PROJECT_NAME"
cd "$PROJECT_NAME"
echo -e "${GREEN}✓ 项目目录创建成功${NC}"
echo ""

# 创建目录结构
echo -e "${BLUE}[2/8] 创建目录结构...${NC}"
mkdir -p src/{api,models,services,utils}
mkdir -p tests/{unit,integration}
mkdir -p scripts
mkdir -p docs
mkdir -p data
echo -e "${GREEN}✓ 目录结构创建成功${NC}"
echo ""

# 创建 README.md
echo -e "${BLUE}[3/8] 创建 README.md...${NC}"
cat > README.md << EOF
# $PROJECT_NAME

## 项目简介
简要描述项目的主要功能和目标。

## 功能特性
- 特性 1
- 特性 2
- 特性 3

## 安装

### 前置要求
- Python 3.11+
- pip

### 安装步骤

\`\`\`bash
# 克隆仓库
git clone <repository-url>
cd $PROJECT_NAME

# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt
\`\`\`

## 使用方法

### 运行项目

\`\`\`bash
python src/main.py
\`\`\`

### 运行测试

\`\`\`bash
# 运行所有测试
pytest tests/

# 运行单元测试
pytest tests/unit/

# 生成覆盖率报告
pytest --cov=src --cov-report=html
\`\`\`

## 项目结构

\`\`\`
$PROJECT_NAME/
├── src/                 # 源代码
│   ├── api/            # API 接口
│   ├── models/         # 数据模型
│   ├── services/       # 业务逻辑
│   └── utils/          # 工具函数
├── tests/              # 测试代码
│   ├── unit/          # 单元测试
│   └── integration/   # 集成测试
├── scripts/            # 脚本
├── docs/               # 文档
└── requirements.txt    # 依赖列表
\`\`\`

## 开发

### 代码规范
- 遵循 PEP 8 规范
- 使用 Black 进行代码格式化
- 使用 Flake8 进行代码检查

### Git 工作流
详见 [DEVELOPMENT_WORKFLOW.md](../DEVELOPMENT_WORKFLOW.md)

### 提交规范
使用 Conventional Commits 规范：
- \`feat\`: 新功能
- \`fix\`: Bug 修复
- \`docs\`: 文档更新
- \`style\`: 代码格式
- \`refactor\`: 重构
- \`perf\`: 性能优化
- \`test\`: 测试相关
- \`chore\`: 构建/工具

示例：
\`\`\`
git commit -m "feat: add user authentication"
\`\`\`

## 常见问题

### 问题 1
解决方案描述

### 问题 2
解决方案描述

## 贡献
欢迎提交 Issue 和 Pull Request。

## 许可证
MIT License

## 联系方式
- 作者：[Your Name]
- 邮箱：[your.email@example.com]
EOF
echo -e "${GREEN}✓ README.md 创建成功${NC}"
echo ""

# 创建 requirements.txt
echo -e "${BLUE}[4/8] 创建 requirements.txt...${NC}"
cat > requirements.txt << EOF
# 核心依赖
# requests>=2.31.0
# pydantic>=2.5.0

# 测试
pytest>=7.4.0
pytest-cov>=4.1.0

# 代码质量
flake8>=6.1.0
black>=23.12.0
mypy>=1.7.0

# 开发工具
python-dotenv>=1.0.0
EOF
echo -e "${GREEN}✓ requirements.txt 创建成功${NC}"
echo ""

# 创建 .env.example
echo -e "${BLUE}[5/8] 创建 .env.example...${NC}"
cat > .env.example << EOF
# 环境配置
# 复制此文件为 .env 并填入实际值

# API Keys
# OPENAI_API_KEY=your_api_key_here

# Database
# DATABASE_URL=sqlite:///./data/app.db

# Logging
# LOG_LEVEL=INFO

# App Config
# DEBUG=False
# PORT=8000
EOF
echo -e "${GREEN}✓ .env.example 创建成功${NC}"
echo ""

# 创建 .gitignore
echo -e "${BLUE}[6/8] 创建 .gitignore...${NC}"
cat > .gitignore << EOF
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

# Database
*.db
*.sqlite
data/*.db

# Logs
*.log
logs/

# Testing
.pytest_cache/
.coverage
htmlcov/
.tox/

# OS
.DS_Store
Thumbs.db

# Project specific
EOF
echo -e "${GREEN}✓ .gitignore 创建成功${NC}"
echo ""

# 创建配置文件
echo -e "${BLUE}[7/8] 创建配置文件...${NC}"

# pytest.ini
cat > pytest.ini << EOF
[pytest]
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts = -v --strict-markers
markers =
    unit: Unit tests
    integration: Integration tests
    slow: Slow running tests
EOF

# pyproject.toml (Black 和 MyPy 配置)
cat > pyproject.toml << EOF
[tool.black]
line-length = 100
target-version = ['py311']
include = '\.pyi?$'
exclude = '''
/(
    \.git
  | \.venv
  | venv
  | env
  | build
  | dist
)/
'''

[tool.mypy]
python_version = "3.11"
warn_return_any = true
warn_unused_configs = true
disallow_untyped_defs = true
EOF
echo -e "${GREEN}✓ 配置文件创建成功${NC}"
echo ""

# 创建示例文件
echo -e "${BLUE}[8/8] 创建示例文件...${NC}"

# __init__.py files
touch src/__init__.py
touch src/api/__init__.py
touch src/models/__init__.py
touch src/services/__init__.py
touch src/utils/__init__.py
touch tests/__init__.py
touch tests/unit/__init__.py
touch tests/integration/__init__.py

# 示例主文件
cat > src/main.py << EOF
#!/usr/bin/env python3
\"\"\"
$PROJECT_NAME - 主入口文件
\"\"\"

from __future__ import annotations


def main() -> None:
    \"\"\"主函数\"\"\"
    print(f"Welcome to $PROJECT_NAME!")
    # TODO: 实现主逻辑


if __name__ == "__main__":
    main()
EOF

# 示例测试文件
cat > tests/unit/test_main.py << EOF
\"\"\"单元测试示例\"\"\"

import pytest
from src.main import main


def test_main(capsys):
    \"\"\"测试主函数\"\"\"
    main()
    captured = capsys.readouterr()
    assert "Welcome to" in captured.out
EOF

# 示例配置类
cat > src/config.py << EOF
\"\"\"配置管理\"\"\"

from __future__ import annotations

from pathlib import Path
from typing import Any

from dotenv import load_dotenv

# 加载环境变量
load_dotenv()


class Config:
    \"\"\"配置类\"\"\"

    def __init__(self) -> None:
        self.project_root = Path(__file__).parent.parent
        self.data_dir = self.project_root / "data"
        self.data_dir.mkdir(exist_ok=True)

    def get(self, key: str, default: Any = None) -> Any:
        \"\"\"获取配置项\"\"\"
        import os
        return os.getenv(key, default)


config = Config()
EOF

# Makefile
cat > Makefile << EOF
.PHONY: help install test lint format clean

help:  ## 显示帮助信息
	@echo "可用命令："
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-15s\033[0m %s\n", $$1, $$2}'

install:  ## 安装依赖
	pip install -r requirements.txt

test:  ## 运行测试
	pytest tests/ -v

test-cov:  ## 运行测试并生成覆盖率报告
	pytest tests/ --cov=src --cov-report=html
	@echo "Coverage report: htmlcov/index.html"

lint:  ## 代码检查
	flake8 src/
	mypy src/

format:  ## 代码格式化
	black src/
	isort src/

clean:  ## 清理临时文件
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	rm -rf htmlcov/ .pytest_cache/
	rm -rf build/ dist/ *.egg-info
EOF

echo -e "${GREEN}✓ 示例文件创建成功${NC}"
echo ""

# 创建开发脚本
cat > scripts/dev.sh << 'EOF'
#!/bin/bash
# 开发环境启动脚本

set -e

# 激活虚拟环境
if [ -d "venv" ]; then
    source venv/bin/activate
fi

# 运行项目
python src/main.py
EOF
chmod +x scripts/dev.sh

cat > scripts/test.sh << 'EOF'
#!/bin/bash
# 测试脚本

set -e

# 激活虚拟环境
if [ -d "venv" ]; then
    source venv/bin/activate
fi

# 运行测试
pytest tests/ -v
EOF
chmod +x scripts/test.sh

# 显示完成信息
echo -e "${GREEN}========================================${NC}"
echo -e "${GREEN}  ✓ 项目初始化完成！${NC}"
echo -e "${GREEN}========================================${NC}"
echo ""
echo -e "${BLUE}项目位置: $(pwd)${NC}"
echo ""
echo -e "${YELLOW}下一步：${NC}"
echo -e "  1. ${GREEN}cd $PROJECT_NAME${NC}"
echo -e "  2. ${GREEN}python -m venv venv${NC}（创建虚拟环境）"
echo -e "  3. ${GREEN}source venv/bin/activate${NC}（激活虚拟环境）"
echo -e "  4. ${GREEN}pip install -r requirements.txt${NC}（安装依赖）"
echo -e "  5. ${GREEN}make test${NC}（运行测试）"
echo ""
echo -e "${YELLOW}可用命令：${NC}"
echo -e "  ${BLUE}make help${NC}    - 查看所有命令"
echo -e "  ${BLUE}make install${NC} - 安装依赖"
echo -e "  ${BLUE}make test${NC}    - 运行测试"
echo -e "  ${BLUE}make lint${NC}    - 代码检查"
echo -e "  ${BLUE}make format${NC}  - 代码格式化"
echo ""
echo -e "${YELLOW}详细文档：${NC}"
echo -e "  ${BLUE}README.md${NC}           - 项目说明"
echo -e "  ${BLUE}DEVELOPMENT_WORKFLOW.md${NC} - 开发流程"
echo ""
