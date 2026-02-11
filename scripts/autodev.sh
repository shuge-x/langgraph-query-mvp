#!/bin/bash
# =============================================================================
# 自动化开发流程框架
# 接收需求 → 自动执行完整的开发流程
# =============================================================================

set -e

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
CYAN='\033[0;36m'
NC='\033[0m'

# 项目根目录
PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
WORKSPACE_ROOT="$PROJECT_ROOT"

# 日志文件
LOG_DIR="$WORKSPACE_ROOT/.autodev/logs"
mkdir -p "$LOG_DIR"
LOG_FILE="$LOG_DIR/autodev_$(date +%Y%m%d_%H%M%S).log"

# 状态文件
STATE_DIR="$WORKSPACE_ROOT/.autodev/state"
mkdir -p "$STATE_DIR"

# 项目配置
PROJECT_DIR=""
PROJECT_NAME=""
BRANCH_NAME=""
COMMIT_HASH=""

# =============================================================================
# 日志函数
# =============================================================================

log() {
    echo -e "$1" | tee -a "$LOG_FILE"
}

log_step() {
    echo ""
    log "${BLUE}========================================${NC}"
    log "${BLUE}  $1${NC}"
    log "${BLUE}========================================${NC}"
}

log_success() {
    log "${GREEN}✓ $1${NC}"
}

log_error() {
    log "${RED}✗ $1${NC}"
}

log_warning() {
    log "${YELLOW}⚠ $1${NC}"
}

log_info() {
    log "${CYAN}ℹ $1${NC}"
}

# =============================================================================
# 工具函数
# =============================================================================

# 保存状态
save_state() {
    local key=$1
    local value=$2
    echo "$value" > "$STATE_DIR/$key"
}

# 加载状态
load_state() {
    local key=$1
    if [ -f "$STATE_DIR/$key" ]; then
        cat "$STATE_DIR/$key"
    else
        echo ""
    fi
}

# 获取当前时间戳
timestamp() {
    date "+%Y-%m-%d %H:%M:%S"
}

# =============================================================================
# Git 操作
# =============================================================================

git_checkout_develop() {
    log_info "切换到 develop 分支..."
    cd "$WORKSPACE_ROOT"
    
    if ! git show-ref --verify --quiet refs/heads/develop; then
        log_warning "develop 分支不存在，从 main 创建..."
        git checkout main
        git checkout -b develop
    else
        git checkout develop
    fi
    
    log_success "已在 develop 分支"
}

git_create_feature_branch() {
    local feature_name=$1
    
    BRANCH_NAME="feature/$feature_name"
    
    log_info "创建功能分支: $BRANCH_NAME"
    
    cd "$WORKSPACE_ROOT"
    
    # 检查分支是否已存在
    if git show-ref --verify --quiet "refs/heads/$BRANCH_NAME"; then
        log_warning "分支 $BRANCH_NAME 已存在，切换到该分支"
        git checkout "$BRANCH_NAME"
    else
        git checkout -b "$BRANCH_NAME"
        log_success "创建功能分支: $BRANCH_NAME"
    fi
}

git_commit_changes() {
    local message=$1
    
    log_info "提交代码: $message"
    
    cd "$WORKSPACE_ROOT"
    git add .
    git commit -m "$message"
    
    COMMIT_HASH=$(git rev-parse HEAD)
    save_state "last_commit_hash" "$COMMIT_HASH"
    
    log_success "提交完成: $COMMIT_HASH"
}

git_push_to_remote() {
    cd "$WORKSPACE_ROOT"
    
    if ! git remote | grep -q "^origin$"; then
        log_warning "没有配置远程仓库"
        return 0
    fi
    
    log_info "推送到远程仓库: $BRANCH_NAME"
    
    if ! git ls-remote --heads origin "$BRANCH_NAME" | grep -q "$BRANCH_NAME"; then
        git push -u origin "$BRANCH_NAME"
    else
        git push origin "$BRANCH_NAME"
    fi
    
    log_success "推送完成"
}

# =============================================================================
# 文档生成
# =============================================================================

generate_prd() {
    local requirement=$1
    local prd_file="$PROJECT_DIR/PRD.md"
    
    log_step "生成需求文档 (PRD.md)"
    
    cat > "$prd_file" << EOF
# 产品需求文档

**生成时间**: $(timestamp)  
**功能名称**: $PROJECT_NAME

---

## 1. 需求背景

<需要手动补充>

## 2. 功能概述

**需求描述**:
$requirement

## 3. 功能列表

### 3.1 核心功能

- [ ] 功能点 1
- [ ] 功能点 2
- [ ] 功能点 3

### 3.2 次要功能

- [ ] 功能点 4
- [ ] 功能点 5

## 4. 用户故事

作为 <用户角色>，我希望 <期望的功能>，以便 <带来的价值>。

### Story 1
**角色**: <用户角色>  
**目标**: <目标>  
**价值**: <价值>

## 5. 验收标准

### AC-1: <验收条件 1>
- Given <前置条件>
- When <触发条件>
- Then <预期结果>

### AC-2: <验收条件 2>
- Given <前置条件>
- When <触发条件>
- Then <预期结果>

## 6. 非功能需求

### 6.1 性能要求
- 响应时间 < 1s
- 支持 1000+ 并发

### 6.2 安全要求
- 数据加密传输
- 用户认证授权

### 6.3 兼容性
- Python 3.11+
- Linux / macOS

## 7. 技术依赖

- Python 3.11+
- 数据库: SQLite / PostgreSQL
- API: REST API

## 8. 时间估算

- 需求分析: 0.5h
- 设计: 0.5h
- 开发: 4h
- 测试: 2h
- 合计: 7h

---

**文档状态**: 草稿  
**最后更新**: $(timestamp)
EOF
    
    log_success "PRD.md 已生成: $prd_file"
    log_info "请完善需求文档内容"
}

generate_tech() {
    local tech_file="$PROJECT_DIR/TECH.md"
    
    log_step "生成技术设计文档 (TECH.md)"
    
    cat > "$tech_file" << EOF
# 技术设计文档

**生成时间**: $(timestamp)  
**项目名称**: $PROJECT_NAME

---

## 1. 系统架构

\`\`\`
┌─────────────┐
│   用户界面   │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  API 层     │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  业务逻辑层  │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  数据访问层  │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│   数据库     │
└─────────────┘
\`\`\`

## 2. 目录结构

\`\`\`
$PROJECT_NAME/
├── src/
│   ├── api/          # API 接口
│   ├── models/       # 数据模型
│   ├── services/     # 业务逻辑
│   └── utils/        # 工具函数
├── tests/
│   ├── unit/         # 单元测试
│   └── integration/  # 集成测试
├── scripts/          # 脚本
└── PRD.md
\`\`\`

## 3. 数据模型

### 3.1 <实体名称>

| 字段 | 类型 | 说明 | 约束 |
|------|------|------|------|
| id | INT | 主键 | PK |
| name | VARCHAR(100) | 名称 | NOT NULL |
| created_at | TIMESTAMP | 创建时间 | DEFAULT NOW() |

### 3.2 <实体名称>

<待补充>

## 4. API 设计

### 4.1 POST /api/<resource>

创建资源

**请求**:
\`\`\`json
{
  "field1": "value1",
  "field2": "value2"
}
\`\`\`

**响应**:
\`\`\`json
{
  "code": 200,
  "message": "success",
  "data": {
    "id": 1
  }
}
\`\`\`

### 4.2 GET /api/<resource>/:id

获取资源

**响应**:
\`\`\`json
{
  "code": 200,
  "message": "success",
  "data": {
    "id": 1,
    "field1": "value1"
  }
}
\`\`\`

## 5. 关键算法

<描述核心算法或逻辑>

## 6. 技术选型

| 技术 | 版本 | 用途 | 说明 |
|------|------|------|------|
| Python | 3.11+ | 开发语言 | |
| SQLite | 3.x | 数据库 | 开发环境 |
| Pydantic | 2.5+ | 数据验证 | |
| pytest | 7.4+ | 测试框架 | |

## 7. 安全设计

### 7.1 认证授权
- 使用 JWT Token
- Token 过期时间: 24h

### 7.2 数据加密
- 密码使用 bcrypt 加密
- 传输使用 HTTPS

### 7.3 SQL 注入防护
- 使用参数化查询
- 输入验证

## 8. 性能优化

### 8.1 数据库
- 添加索引
- 查询优化

### 8.2 缓存
- Redis 缓存热点数据

### 8.3 并发
- 使用异步 I/O

## 9. 错误处理

### 9.1 错误码定义

| 错误码 | 说明 | 处理方式 |
|--------|------|----------|
| 400 | 请求参数错误 | 返回错误详情 |
| 401 | 未授权 | 重定向登录 |
| 404 | 资源不存在 | 返回 404 |
| 500 | 服务器错误 | 记录日志 |

### 9.2 异常处理

\`\`\`python
try:
    # 业务逻辑
    pass
except ValidationError as e:
    return error_response(400, str(e))
except Exception as e:
    logger.error(f"Unexpected error: {e}")
    return error_response(500, "Internal server error")
\`\`\`

## 10. 测试策略

### 10.1 单元测试
- 覆盖率 > 80%
- Mock 外部依赖

### 10.2 集成测试
- API 测试
- 数据库集成

### 10.3 端到端测试
- 模拟用户场景

## 11. 部署方案

### 11.1 开发环境
- 本地运行
- SQLite 数据库

### 11.2 生产环境
- Docker 容器
- PostgreSQL 数据库

## 12. 风险评估

| 风险 | 影响 | 概率 | 应对措施 |
|------|------|------|----------|
| 性能瓶颈 | 高 | 中 | 添加缓存、优化查询 |
| 数据一致性 | 高 | 低 | 使用事务 |
| 安全漏洞 | 高 | 低 | 代码审查、渗透测试 |

## 13. 参考文档

- [Python 最佳实践](https://docs.python-guide.org/)
- [Pydantic 文档](https://docs.pydantic.dev/)

---

**文档状态**: 草稿  
**最后更新**: $(timestamp)
EOF
    
    log_success "TECH.md 已生成: $tech_file"
    log_info "请完善技术设计文档内容"
}

# =============================================================================
# 开发流程
# =============================================================================

phase_requirement() {
    local requirement=$1
    
    log_step "阶段一：需求分析"
    
    # 创建项目目录
    PROJECT_NAME=$(echo "$requirement" | head -c 50 | tr ' ' '-' | tr '[:upper:]' '[:lower:]')
    PROJECT_NAME="${PROJECT_NAME%-}"
    PROJECT_DIR="$WORKSPACE_ROOT/$PROJECT_NAME"
    
    mkdir -p "$PROJECT_DIR"
    cd "$PROJECT_DIR"
    
    log_info "项目目录: $PROJECT_DIR"
    
    # 生成 PRD
    generate_prd "$requirement"
    
    # 保存状态
    save_state "project_name" "$PROJECT_NAME"
    save_state "project_dir" "$PROJECT_DIR"
    
    log_info "需求分析完成，请确认 PRD.md"
    read -p "按 Enter 继续..."
}

phase_design() {
    log_step "阶段二：技术设计"
    
    # 生成 TECH
    generate_tech
    
    log_info "技术设计完成，请确认 TECH.md"
    read -p "按 Enter 继续..."
}

phase_development() {
    log_step "阶段三：开发"
    
    log_info "创建项目结构..."
    
    # 创建目录结构
    mkdir -p src/{api,models,services,utils}
    mkdir -p tests/{unit,integration}
    mkdir -p scripts
    mkdir -p data
    
    # 创建 __init__.py
    touch src/__init__.py
    touch src/api/__init__.py
    touch src/models/__init__.py
    touch src/services/__init__.py
    touch src/utils/__init__.py
    touch tests/__init__.py
    touch tests/unit/__init__.py
    touch tests/integration/__init__.py
    
    log_success "项目结构创建完成"
    
    # 创建 requirements.txt
    cat > "$PROJECT_DIR/requirements.txt" << EOF
# 核心依赖
pydantic>=2.5.0
python-dotenv>=1.0.0

# 数据库
# sqlalchemy>=2.0.0

# 测试
pytest>=7.4.0
pytest-cov>=4.1.0

# 代码质量
flake8>=6.1.0
black>=23.12.0
mypy>=1.7.0
EOF
    
    log_success "requirements.txt 已创建"
    
    log_info "开发准备完成，请开始编写代码"
    read -p "按 Enter 继续..."
}

phase_testing() {
    log_step "阶段四：测试"
    
    # 创建测试示例
    cat > "$PROJECT_DIR/tests/unit/test_example.py" << 'EOF'
"""单元测试示例"""

import pytest


def test_example():
    """示例测试"""
    assert 1 + 1 == 2
EOF
    
    log_success "测试框架已设置"
    
    # 运行测试
    cd "$PROJECT_DIR"
    
    log_info "运行测试..."
    
    if python3 -m pytest tests/ -v 2>&1 | tee -a "$LOG_FILE"; then
        log_success "测试通过"
    else
        log_warning "测试未通过或未安装依赖"
    fi
}

phase_commit() {
    log_step "阶段五：提交代码"
    
    # 检查是否有更改
    cd "$PROJECT_DIR"
    
    if [ -z "$(git status --porcelain)" ]; then
        log_warning "没有需要提交的更改"
        return
    fi
    
    log_info "当前更改:"
    git status --short
    
    # 提交
    read -p "请输入提交信息 (默认: feat: implement core functionality): " commit_msg
    commit_msg=${commit_msg:-"feat: implement core functionality"}
    
    git_commit_changes "$commit_msg"
    
    # 推送
    read -p "是否推送到远程仓库？(y/n): " push_choice
    if [[ "$push_choice" =~ ^[Yy]$ ]]; then
        git_push_to_remote
    fi
}

phase_review() {
    log_step "阶段六：代码审查"
    
    log_info "请执行以下步骤:"
    echo "  1. 检查代码规范"
    echo "  2. 检查测试覆盖率"
    echo "  3. 创建 Pull Request"
    echo ""
    
    log_info "检查代码规范..."
    cd "$PROJECT_DIR"
    
    if command -v flake8 &> /dev/null; then
        flake8 src/ || true
    else
        log_warning "flake8 未安装"
    fi
    
    log_info "代码审查完成"
}

# =============================================================================
# 主流程
# =============================================================================

main() {
    log "${CYAN}╔════════════════════════════════════════╗${NC}"
    log "${CYAN}║     自动化开发流程框架 v1.0            ║${NC}"
    log "${CYAN}╚════════════════════════════════════════╝${NC}"
    log ""
    log "${BLUE}日志文件: $LOG_FILE${NC}"
    
    # 检查 Git 仓库
    if [ ! -d "$WORKSPACE_ROOT/.git" ]; then
        log_warning "当前目录不是 Git 仓库"
        read -p "是否初始化 Git 仓库？(y/n): " init_choice
        if [[ "$init_choice" =~ ^[Yy]$ ]]; then
            cd "$WORKSPACE_ROOT"
            git init
            log_success "Git 仓库已初始化"
        else
            log_error "需要 Git 仓库才能继续"
            exit 1
        fi
    fi
    
    # 获取需求
    echo ""
    log_info "请输入需求描述（例如：创建一个用户登录系统）:"
    read -r requirement
    
    if [ -z "$requirement" ]; then
        log_error "需求描述不能为空"
        exit 1
    fi
    
    # 切换到 develop 并创建功能分支
    git_checkout_develop
    git_create_feature_branch "$(echo "$requirement" | head -c 30 | tr ' ' '-')"
    
    # 执行开发流程
    phase_requirement "$requirement"
    phase_design
    phase_development
    phase_testing
    phase_commit
    phase_review
    
    # 完成
    log_step "开发流程完成！"
    log_info "项目位置: $PROJECT_DIR"
    log_info "分支名称: $BRANCH_NAME"
    log_info "提交哈希: $(load_state last_commit_hash)"
    log ""
    log_success "下一步："
    echo "  1. 完善 PRD.md 和 TECH.md"
    echo "  2. 实现核心功能"
    echo "  3. 编写更多测试"
    echo "  4. 提交并创建 PR"
    echo ""
    log_info "日志文件: $LOG_FILE"
}

# 运行主流程
main "$@"
