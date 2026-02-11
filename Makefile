.PHONY: help install test lint format clean build push deploy

help:  ## 显示帮助信息
	@echo "可用命令："
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-20s\033[0m %s\n", $$1, $$2}'

install:  ## 安装依赖
	cd langgraph-query-mvp && pip install -r requirements.txt

test:  ## 运行测试
	cd langgraph-query-mvp && pytest tests/ -v

test-unit:  ## 运行单元测试
	cd langgraph-query-mvp && pytest tests/unit/ -v

test-integration:  ## 运行集成测试
	cd langgraph-query-mvp && pytest tests/integration/ -v

test-cov:  ## 运行测试并生成覆盖率报告
	cd langgraph-query-mvp && pytest tests/ --cov=agents --cov=models --cov-report=html

lint:  ## 代码检查
	cd langgraph-query-mvp && flake8 agents/ models/
	cd langgraph-query-mvp && black --check .
	cd langgraph-query-mvp && mypy agents/ models/ --ignore-missing-imports || true

format:  ## 代码格式化
	cd langgraph-query-mvp && black agents/ models/ tests/

clean:  ## 清理临时文件
	find langgraph-query-mvp -type d -name "__pycache__" -exec rm -rf {} +
	find langgraph-query-mvp -type f -name "*.pyc" -delete
	find langgraph-query-mvp -type f -name "*.pyo" -delete
	find . -type d -name ".pytest_cache" -exec rm -rf {} +
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	find . -type d -name "htmlcov" -exec rm -rf {} +
	rm -f .coverage
	rm -f langgraph-query-mvp/query_mvp.db

build:  ## 构建 Docker 镜像
	docker build -t langgraph-query-mvp:latest .

docker-run:  ## 运行 Docker 容器
	docker-compose up -d

docker-stop:  ## 停止 Docker 容器
	docker-compose down

docker-logs:  ## 查看 Docker 日志
	docker-compose logs -f

push-github:  ## 推送到 GitHub
	bash scripts/push_to_github.sh

quick-check:  ## 运行快速检查
	cd langgraph-query-mvp && bash quick_check.sh

dev:  ## 开发环境启动
	cd langgraph-query-mvp && bash start.sh

# Git 相关
git-status:  ## 查看 Git 状态
	git status

git-push:  ## 推送到当前分支
	git push

git-pull:  ## 拉取最新代码
	git pull

# 分支管理
branch-feature:  ## 创建功能分支（需要参数 BRANCH_NAME）
	@if [ -z "$(BRANCH_NAME)" ]; then \
		echo "错误：请指定 BRANCH_NAME"; \
		exit 1; \
	fi
	git checkout develop
	git checkout -b feature/$(BRANCH_NAME)

branch-hotfix:  ## 创建修复分支（需要参数 BRANCH_NAME）
	@if [ -z "$(BRANCH_NAME)" ]; then \
		echo "错误：请指定 BRANCH_NAME"; \
		exit 1; \
	fi
	git checkout main
	git checkout -b hotfix/$(BRANCH_NAME)

# CI/CD 相关
ci-local:  ## 本地运行 CI 检查
	@echo "运行本地 CI 检查..."
	@make lint
	@make test
	@echo "✓ CI 检查通过"

ci-format:  ## 修复代码格式问题
	@make format
	@echo "✓ 代码格式已修复"

# 文档
docs-open:  ## 打开文档
	@echo "可用文档："
	@echo "  - README.md: langgraph-query-mvp/README.md"
	@echo "  - PRD.md: langgraph-query-mvp/PRD.md"
	@echo "  - TECH.md: langgraph-query-mvp/TECH.md"
	@echo "  - GitHub Actions: GITHUB_ACTIONS_GUIDE.md"

# 项目相关
init-project:  ## 初始化新项目（需要参数 PROJECT_NAME）
	@if [ -z "$(PROJECT_NAME)" ]; then \
		echo "错误：请指定 PROJECT_NAME"; \
		exit 1; \
	fi
	bash scripts/project_init.sh $(PROJECT_NAME)

# 快速命令
t: test
tu: test-unit
ti: test-integration
l: lint
f: format
c: clean
