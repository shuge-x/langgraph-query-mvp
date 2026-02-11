# 开发流程快速指南

**版本**：v1.0  
**日期**：2026-02-11

---

## 🚀 快速开始

### 第一次使用？三步走：

#### 1️⃣ 初始化 Git 工作流（已有项目）
```bash
cd /home/node/.openclaw/workspace
bash scripts/git_init_workflow.sh
```

#### 2️⃣ 创建新项目
```bash
bash scripts/project_init.sh my-project
```

#### 3️⃣ 开始开发
```bash
cd my-project
make install    # 安装依赖
make test        # 运行测试
```

---

## 📋 核心流程

### 开发新功能（5步）

```bash
# 1. 切换到 develop 分支
git checkout develop

# 2. 创建功能分支
git checkout -b feature/user-login

# 3. 开发代码
vim src/main.py
vim tests/test_main.py

# 4. 提交代码（遵循规范）
git add .
git commit -m "feat(auth): add user login functionality"

# 5. 推送并创建 PR
git push origin feature/user-login
```

### Bug 修复（5步）

```bash
# 1. 从 develop 创建修复分支
git checkout develop
git checkout -b hotfix/login-bug

# 2. 修复代码
vim src/main.py

# 3. 测试
make test

# 4. 提交
git add .
git commit -m "fix(auth): resolve token expiration issue"

# 5. 推送
git push origin hotfix/login-bug
```

### 发布新版本（5步）

```bash
# 1. 从 develop 创建发布分支
git checkout develop
git checkout -b release/v1.0.0

# 2. 更新版本号和 CHANGELOG
vim CHANGELOG.md

# 3. 合并到 main
git checkout main
git merge --no-ff release/v1.0.0

# 4. 打标签
git tag -a v1.0.0 -m "Release version 1.0.0"
git push origin v1.0.0

# 5. 合并回 develop
git checkout develop
git merge --no-ff release/v1.0.0
```

---

## 📝 提交规范

### 格式
```
<type>(<scope>): <subject>
```

### 类型说明
| 类型 | 说明 | 示例 |
|------|------|------|
| `feat` | 新功能 | `feat(user): add registration` |
| `fix` | Bug 修复 | `fix(auth): resolve timeout` |
| `docs` | 文档更新 | `docs(readme): update install` |
| `style` | 代码格式 | `style: format code` |
| `refactor` | 重构 | `refactor(auth): simplify flow` |
| `perf` | 性能优化 | `perf: optimize query` |
| `test` | 测试相关 | `test(auth): add unit tests` |
| `chore` | 构建/工具 | `chore: update deps` |

### 示例
```bash
# ✅ 好的提交
git commit -m "feat(auth): add user login with JWT token"

# ✅ 好的提交（带正文）
git commit -m "fix(auth): resolve token expiration issue

- Adjust token expiration time to 24 hours
- Add refresh token mechanism
- Fix error handling"

# ❌ 错误的提交
git commit -m "fix bug"  # 太简单
git commit -m "Add login feature and fix bug"  # 多个变更
```

---

## 🧪 测试规范

### 测试命令
```bash
# 运行所有测试
make test

# 运行单元测试
pytest tests/unit/ -v

# 生成覆盖率报告
make test-cov

# 运行特定测试
pytest tests/unit/test_main.py::test_main -v
```

### 测试覆盖率目标
- **单元测试**：> 80%
- **集成测试**：> 70%
- **核心功能**：100%

---

## 🔍 代码检查

### 检查命令
```bash
# 代码格式检查
make lint

# 代码格式化
make format

# 类型检查
mypy src/
```

### 检查清单
- [ ] 代码符合 PEP 8 规范
- [ ] 有必要的注释
- [ ] 类型注解完整
- [ ] 单元测试通过

---

## 📚 文档规范

### 必需文档
1. **README.md** - 项目说明
2. **PRD.md** - 产品需求（新功能时）
3. **TECH.md** - 技术设计（复杂功能时）
4. **CHANGELOG.md** - 变更日志
5. **ACCEPTANCE_MANUAL.md** - 验收手册

### 文档更新时机
- 新功能开发前：编写 PRD.md 和 TECH.md
- 代码变更时：同步更新相关文档
- 发布前：更新 CHANGELOG.md

---

## 🌳 Git 分支策略

### 分支结构
```
main         # 主分支（生产环境）
  ↓
develop      # 开发分支
  ↓
feature/*    # 功能分支
hotfix/*     # 紧急修复
release/*    # 发布分支
```

### 分支命名规范
- `feature/功能名称` - 新功能
  - 示例：`feature/user-login`
- `hotfix/修复名称` - 紧急修复
  - 示例：`hotfix/login-timeout`
- `release/版本号` - 发布准备
  - 示例：`release/v1.0.0`

---

## 🔄 完整开发流程

### 新功能开发流程

```
需求分析
  ↓
编写 PRD.md
  ↓
编写 TECH.md
  ↓
创建功能分支
  ↓
开发代码 + 编写测试
  ↓
本地测试通过
  ↓
提交代码（遵循规范）
  ↓
推送并创建 PR
  ↓
代码审查
  ↓
合并到 develop
  ↓
（重复以上步骤）
  ↓
发布时：创建 release 分支
  ↓
合并到 main 并打标签
  ↓
部署发布
```

### 日常开发检查清单

开始开发前：
- [ ] 已阅读 PRD.md
- [ ] 已阅读 TECH.md
- [ ] 已从 develop 创建功能分支
- [ ] 已拉取最新代码

开发过程中：
- [ ] 代码符合规范
- [ ] 有必要的注释
- [ ] 单元测试编写完成
- [ ] 本地测试通过

提交前：
- [ ] 测试全部通过
- [ ] 代码检查通过
- [ ] 提交信息符合规范
- [ ] 文档已更新

---

## 🛠️ 常用命令速查

### Git 命令
```bash
git st              # 查看状态（别名）
git co develop      # 切换分支（别名）
git br              # 查看分支（别名）
git log --oneline   # 查看提交历史
git diff            # 查看变更
```

### 开发命令
```bash
make install        # 安装依赖
make test           # 运行测试
make lint           # 代码检查
make format         # 代码格式化
make clean          # 清理临时文件
```

### 其他命令
```bash
python -m pytest   # 直接运行 pytest
black src/          # 格式化代码
flake8 src/         # 代码检查
```

---

## ⚠️ 常见问题

### Q1: 如何处理代码冲突？
```bash
# 拉取最新代码
git pull origin develop

# 解决冲突
vim 冲突文件

# 标记为已解决
git add 冲突文件
git commit -m "chore: resolve merge conflicts"
```

### Q2: 如何回滚提交？
```bash
# 回滚最后一次提交（保留更改）
git reset --soft HEAD~1

# 回滚最后一次提交（丢弃更改）
git reset --hard HEAD~1

# 回滚已推送的提交（创建新提交）
git revert <commit-hash>
```

### Q3: 如何查看提交历史？
```bash
# 简洁视图
git log --oneline --graph --all

# 详细视图
git log -p

# 查看文件历史
git log --follow filename
```

---

## 📖 详细文档

- **完整开发流程**：[DEVELOPMENT_WORKFLOW.md](./DEVELOPMENT_WORKFLOW.md)
- **项目初始化脚本**：`scripts/git_init_workflow.sh`
- **提交检查脚本**：`scripts/commit_check.sh`
- **项目模板**：`scripts/project_init.sh`

---

## ✅ 最佳实践

1. **小步快跑**：频繁提交，每个提交只做一件事
2. **测试先行**：先写测试，再写代码
3. **代码审查**：所有代码必须经过审查
4. **文档同步**：代码变更时同步更新文档
5. **及时沟通**：遇到问题及时反馈

---

**文档维护**：术维斯1号  
**最后更新**：2026-02-11
