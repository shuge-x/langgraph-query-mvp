# 开发流程规范

**版本**：v1.0  
**日期**：2026-02-11  
**适用范围**：所有软件项目

---

## 📋 目录

1. [流程概览](#流程概览)
2. [阶段一：需求分析](#阶段一需求分析)
3. [阶段二：设计阶段](#阶段二设计阶段)
4. [阶段三：开发阶段](#阶段三开发阶段)
5. [阶段四：测试阶段](#阶段四测试阶段)
6. [阶段五：代码审查](#阶段五代码审查)
7. [阶段六：部署发布](#阶段六部署发布)
8. [Git 工作流](#git-工作流)
9. [提交规范](#提交规范)
10. [自动化测试](#自动化测试)
11. [文档规范](#文档规范)

---

## 流程概览

```
需求分析 → 设计 → 开发 → 测试 → 代码审查 → 部署发布
    ↓        ↓      ↓      ↓        ↓         ↓
  PRD.md   TECH.md  dev/    test/    PR合并    release/
```

**核心原则**：
- ✅ 每个阶段都有明确的产出物
- ✅ 所有代码必须经过测试
- ✅ 所有代码必须经过审查
- ✅ 使用 Git 分支管理
- ✅ 自动化测试覆盖核心功能

---

## 阶段一：需求分析

### 目标
明确需求范围，输出需求文档

### 交付物
1. **PRD.md**（产品需求文档）
   - 需求背景
   - 功能列表
   - 用户故事
   - 验收标准

### 检查清单
- [ ] 需求边界清晰
- [ ] 功能点明确
- [ ] 验收标准可测试
- [ ] 技术依赖已识别

---

## 阶段二：设计阶段

### 目标
技术设计，输出技术方案

### 交付物
1. **TECH.md**（技术设计文档）
   - 系统架构
   - 数据模型
   - 接口设计
   - 技术选型
   - 风险评估

2. **目录结构**（如需要）
   ```
   project/
   ├── docs/          # 文档
   ├── src/           # 源代码
   ├── tests/         # 测试
   ├── scripts/       # 脚本
   └── requirements.txt
   ```

### 检查清单
- [ ] 架构图清晰
- [ ] 接口定义明确
- [ ] 数据模型合理
- [ ] 风险有应对方案

---

## 阶段三：开发阶段

### 目标
完成功能开发，遵循代码规范

### 工作流程

#### 1. 创建功能分支
```bash
git checkout -b feature/功能名称
```

#### 2. 编写代码
- 遵循代码规范（PEP 8 for Python）
- 添加必要的注释
- 编写单元测试

#### 3. 本地测试
```bash
# 运行测试
python -m pytest tests/

# 运行代码检查
flake8 src/
```

### 代码规范

#### Python 代码规范
```python
# ✅ 好的示例
def calculate_total(items: list[dict]) -> float:
    """
    计算订单总金额
    
    Args:
        items: 商品列表，每个商品包含 price 和 quantity
        
    Returns:
        总金额
    """
    total = sum(item['price'] * item['quantity'] for item in items)
    return total
```

#### 文件命名规范
- 模块文件：`snake_case.py`
- 类名：`PascalCase`
- 函数名：`snake_case`
- 常量：`UPPER_SNAKE_CASE`

### 检查清单
- [ ] 代码符合规范
- [ ] 有必要的注释
- [ ] 单元测试通过
- [ ] 本地环境运行正常

---

## 阶段四：测试阶段

### 测试类型

#### 1. 单元测试
- 测试单个函数/类
- 使用 `pytest` 框架
- 覆盖率 > 80%

```python
# tests/test_calculator.py
def test_calculate_total():
    items = [{'price': 10, 'quantity': 2}]
    assert calculate_total(items) == 20
```

#### 2. 集成测试
- 测试模块间交互
- 使用真实或 Mock 的依赖

#### 3. 端到端测试
- 模拟用户场景
- 使用 `test.py` 或类似脚本

#### 4. 验收测试
- 按照 `ACCEPTANCE_MANUAL.md` 执行
- 记录测试结果

### 测试命令
```bash
# 单元测试
pytest tests/ -v --cov=src

# 集成测试
pytest tests/integration/ -v

# 完整测试套件
pytest tests/ -v --cov=src --cov-report=html
```

### 检查清单
- [ ] 单元测试通过
- [ ] 测试覆盖率达标
- [ ] 集成测试通过
- [ ] 验收测试通过

---

## 阶段五：代码审查

### 目标
保证代码质量，促进知识分享

### 审查流程

#### 1. 提交 Pull Request
```bash
git push origin feature/功能名称
# 在 Git 仓库界面创建 PR
```

#### 2. PR 描述模板
```markdown
## 变更说明
- [ ] 新增功能：xxx
- [ ] Bug 修复：xxx
- [ ] 性能优化：xxx

## 测试情况
- [ ] 单元测试通过
- [ ] 集成测试通过
- [ ] 验收测试通过

## 相关 Issue
Closes #123

## 截图/日志
（如果有）
```

#### 3. 审查要点
- 代码逻辑正确性
- 代码规范遵循
- 测试覆盖率
- 文档完整性

### 检查清单
- [ ] PR 描述清晰
- [ ] 测试结果附上
- [ ] 审查意见已处理
- [ ] 无重大问题

---

## 阶段六：部署发布

### 目标
将代码部署到目标环境

### 发布流程

#### 1. 合并到主分支
```bash
git checkout main
git merge feature/功能名称
```

#### 2. 创建发布标签
```bash
git tag -a v1.0.0 -m "Release version 1.0.0"
git push origin v1.0.0
```

#### 3. 部署
```bash
# 根据项目执行部署脚本
./scripts/deploy.sh
```

### 版本号规范（Semantic Versioning）
- `MAJOR.MINOR.PATCH`
  - MAJOR：不兼容的 API 修改
  - MINOR：向后兼容的功能新增
  - PATCH：向后兼容的问题修复

示例：
- `v1.0.0` → `v1.0.1`（Bug 修复）
- `v1.0.1` → `v1.1.0`（新增功能）
- `v1.1.0` → `v2.0.0`（重大变更）

### 检查清单
- [ ] 代码已合并到 main
- [ ] 版本号已更新
- [ ] 变更日志已更新
- [ ] 部署成功

---

## Git 工作流

### 分支策略

```
main           # 主分支，生产环境代码
  ↓
develop        # 开发分支，集成最新功能
  ↓
feature/*      # 功能分支，开发新功能
hotfix/*       # 紧急修复分支
release/*      # 发布分支
```

### 分支说明

#### main（主分支）
- 生产环境代码
- 只接受来自 develop 或 release 的合并
- 受保护，禁止直接推送

#### develop（开发分支）
- 开发集成分支
- 功能完成后合并到这里
- 定期合并到 main

#### feature/功能名称（功能分支）
- 从 develop 创建
- 完成后合并回 develop
- 命名规范：`feature/user-login`

#### hotfix/修复名称（紧急修复）
- 从 main 创建
- 修复后合并回 main 和 develop
- 命名规范：`hotfix/critical-bug`

#### release/版本号（发布分支）
- 从 develop 创建
- 准备发布时创建
- 完成后合并到 main 和 develop
- 命名规范：`release/v1.0.0`

### 分支操作示例

#### 开始新功能
```bash
# 从 develop 创建功能分支
git checkout develop
git pull origin develop
git checkout -b feature/user-login

# 开发...
# 提交代码
git add .
git commit -m "feat: add user login functionality"

# 推送到远程
git push origin feature/user-login
```

#### 完成功能
```bash
# 合并回 develop
git checkout develop
git pull origin develop
git merge --no-ff feature/user-login

# 删除功能分支
git branch -d feature/user-login
git push origin --delete feature/user-login
```

#### 紧急修复
```bash
# 从 main 创建修复分支
git checkout main
git pull origin main
git checkout -b hotfix/critical-bug

# 修复...
git add .
git commit -m "fix: resolve critical login bug"

# 合并回 main 和 develop
git checkout main
git merge --no-ff hotfix/critical-bug
git tag -a v1.0.1 -m "Hotfix version 1.0.1"

git checkout develop
git merge --no-ff hotfix/critical-bug

# 删除分支
git branch -d hotfix/critical-bug
```

---

## 提交规范

### 提交信息格式

使用 Conventional Commits 规范：

```
<type>(<scope>): <subject>

<body>

<footer>
```

### Type 类型

| Type | 说明 | 示例 |
|------|------|------|
| feat | 新功能 | feat: add user login |
| fix | Bug 修复 | fix: resolve login timeout |
| docs | 文档更新 | docs: update API docs |
| style | 代码格式（不影响功能） | style: format code |
| refactor | 重构 | refactor: simplify auth flow |
| perf | 性能优化 | perf: optimize query |
| test | 测试相关 | test: add unit tests |
| chore | 构建/工具 | chore: update deps |
| revert | 回滚提交 | revert: fix login bug |

### 提交示例

```bash
# 新功能
git commit -m "feat(user): add user registration with email verification"

# Bug 修复
git commit -m "fix(auth): resolve token expiration issue
- Adjust token expiration time to 24 hours
- Add refresh token mechanism"

# 文档更新
git commit -m "docs(readme): update installation instructions"

# 破坏性变更
git commit -m "feat(api)!: remove deprecated user endpoint

BREAKING CHANGE: The /users endpoint is removed. Use /api/v2/users instead."
```

### 提交频率
- 小步快跑，频繁提交
- 每个提交只做一件事
- 提交前本地测试通过

---

## 自动化测试

### 测试脚本示例

#### start.sh（开发启动脚本）
- 环境检查
- 依赖安装
- 数据库初始化
- 运行测试

#### quick_check.sh（快速检查脚本）
```bash
#!/bin/bash
# 快速代码检查

echo "Running code quality checks..."

# 代码格式检查
echo "1. Code style check..."
flake8 src/

# 类型检查（如使用 mypy）
echo "2. Type checking..."
mypy src/

# 运行测试
echo "3. Running tests..."
pytest tests/ -v
```

### CI/CD 集成（可选）

#### .github/workflows/test.yml
```yaml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
          pip install pytest pytest-cov flake8
      - name: Run tests
        run: |
          flake8 src/
          pytest tests/ --cov=src --cov-report=xml
```

---

## 文档规范

### 文档类型

#### 1. README.md（项目说明）
- 项目简介
- 安装步骤
- 使用方法
- 常见问题

#### 2. PRD.md（需求文档）
- 需求背景
- 功能列表
- 用户故事
- 验收标准

#### 3. TECH.md（技术设计）
- 系统架构
- 数据模型
- 接口设计
- 技术选型

#### 4. ACCEPTANCE_MANUAL.md（验收手册）
- 验收标准
- 测试步骤
- 验收表格

#### 5. CHANGELOG.md（变更日志）
```markdown
# Changelog

## [1.0.0] - 2026-02-11

### Added
- User login functionality
- Email verification

### Fixed
- Token expiration issue

### Changed
- Updated dependencies
```

### 文档检查清单
- [ ] README.md 完整
- [ ] 安装步骤清晰
- [ ] 代码注释充分
- [ ] API 文档更新
- [ ] 变更日志记录

---

## 🚀 快速开始检查清单

### 项目启动
- [ ] 创建 Git 仓库
- [ ] 初始化分支结构
- [ ] 创建 README.md
- [ ] 设置 .gitignore

### 功能开发
- [ ] 编写 PRD.md
- [ ] 编写 TECH.md
- [ ] 创建功能分支
- [ ] 编写代码
- [ ] 编写测试
- [ ] 提交 PR
- [ ] 代码审查
- [ ] 合并到 develop

### 发布准备
- [ ] 创建 release 分支
- [ ] 运行完整测试
- [ ] 更新 CHANGELOG.md
- [ ] 更新版本号
- [ ] 合并到 main
- [ ] 打标签
- [ ] 部署

---

## 📊 流程总结

| 阶段 | 交付物 | 检查点 | 负责人 |
|------|--------|--------|--------|
| 需求分析 | PRD.md | 需求确认 | 产品/技术 |
| 设计阶段 | TECH.md | 设计评审 | 技术负责人 |
| 开发阶段 | 功能代码 | 代码规范 | 开发者 |
| 测试阶段 | 测试报告 | 测试通过 | 测试/开发者 |
| 代码审查 | PR 审查记录 | 审查通过 | 代码审查者 |
| 部署发布 | 发布说明 | 部署成功 | 运维/开发者 |

---

## 🔧 工具推荐

### 代码质量
- **flake8**：Python 代码检查
- **black**：代码格式化
- **mypy**：类型检查
- **pylint**：高级代码分析

### 测试
- **pytest**：测试框架
- **pytest-cov**：覆盖率测试
- **unittest**：内置测试框架

### 文档
- **Sphinx**：API 文档生成
- **Markdown**：项目文档

### Git
- **GitHub/GitLab**：代码托管
- **Git Flow**：分支管理

---

## 📌 注意事项

1. **不要跳过测试**
   - 所有代码必须经过测试
   - 新功能必须有单元测试

2. **保持提交清晰**
   - 每个提交只做一件事
   - 提交信息清晰描述变更

3. **及时沟通**
   - 遇到问题及时反馈
   - 设计变更需要评审

4. **文档更新**
   - 代码变更同步更新文档
   - 发布时更新 CHANGELOG

---

**文档维护**：术维斯1号  
**最后更新**：2026-02-11
