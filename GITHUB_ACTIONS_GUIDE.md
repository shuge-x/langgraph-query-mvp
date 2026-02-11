# GitHub Actions CI/CD 配置

本项目配置了完整的 GitHub Actions CI/CD 流水线。

## 📦 工作流

### 1. Test Workflow (`.github/workflows/test.yml`)

**触发条件**:
- 推送到 `main`, `develop`, `feature/*` 分支
- Pull Request 到 `main` 或 `develop`

**工作内容**:
- **Quick Test**: 快速测试（10 分钟超时）
  - 安装依赖
  - 运行单元测试
  - 运行集成测试

- **Full Test Suite**: 完整测试套件（15 分钟超时）
  - 运行所有测试
  - 生成覆盖率报告
  - 检查覆盖率阈值（> 60%）
  - 上传覆盖率报告

- **Quick Check**: 运行快速检查脚本
  - 执行 `quick_check.sh`

### 2. CI/CD Pipeline (`.github/workflows/ci-cd.yml`)

**触发条件**:
- 推送到 `main` 或 `develop` 分支
- Pull Request 到 `main` 或 `develop`

**工作内容**:
- **Lint**: 代码质量检查
  - Flake8 代码检查
  - Black 格式检查
  - MyPy 类型检查

- **Test**: 多版本测试
  - Python 3.10, 3.11, 3.12
  - 运行测试套件
  - 生成覆盖率报告
  - 上传到 Codecov

- **Security**: 安全扫描
  - Trivy 漏洞扫描
  - 上传结果到 GitHub Security

- **Build**: 构建 Docker 镜像（仅 main 分支）
  - 使用 Docker Buildx
  - 推送到 Docker Hub

## 🚀 使用方法

### 方法一：使用推送脚本（推荐）

```bash
# 在项目根目录运行
bash scripts/push_to_github.sh
```

脚本会：
1. 检查 Git 仓库状态
2. 提交未提交的更改
3. 配置远程仓库（如果需要）
4. 推送到 GitHub

### 方法二：手动推送

```bash
# 1. 在 GitHub 上创建新仓库

# 2. 添加远程仓库
git remote add origin https://github.com/你的用户名/你的仓库名.git

# 3. 提交更改
git add .
git commit -m "ci: add GitHub Actions workflow"

# 4. 推送到 GitHub
git push -u origin develop
```

## 🔧 配置 Secrets

### Docker Hub 推送（可选）

如果需要构建和推送 Docker 镜像，需要配置以下 Secrets：

1. 在 GitHub 仓库中，进入 **Settings** → **Secrets and variables** → **Actions**
2. 添加以下 Secrets：

| Secret 名称 | 说明 | 获取方式 |
|------------|------|----------|
| `DOCKER_USERNAME` | Docker Hub 用户名 | 你的 Docker Hub 用户名 |
| `DOCKER_PASSWORD` | Docker Hub 密码或 Token | Docker Hub Access Token |

**创建 Docker Hub Access Token**:
1. 访问 https://hub.docker.com/settings/security
2. 点击 "New Access Token"
3. 输入描述，选择权限
4. 复制生成的 Token

### Codecov（可选）

如果需要上传覆盖率报告到 Codecov：

1. 访问 https://codecov.io/
2. 使用 GitHub 账号登录
3. 添加你的仓库
4. 复制上传 Token（如果需要）

## 📊 查看构建状态

### 1. GitHub Actions 页面

访问你的 GitHub 仓库 → **Actions** 标签

### 2. Commit 状态

每次 Commit 旁边会显示绿色的 ✅ 或红色的 ❌

### 3. Pull Request Checks

在 Pull Request 中会显示所有检查状态

## 🐛 调试失败的工作流

### 1. 查看日志

点击失败的 Job → 点击失败的 Step → 查看详细日志

### 2. 本地复现

```bash
# 运行测试
cd langgraph-query-mvp
pytest tests/ -v

# 运行代码检查
flake8 langgraph-query-mvp/
black --check langgraph-query-mvp/

# 运行快速检查
bash quick_check.sh
```

### 3. 重新运行工作流

在 Actions 页面 → 选择失败的运行 → 点击右上角 "Re-run all jobs"

## 📝 自定义工作流

### 修改触发条件

编辑 `.github/workflows/test.yml` 或 `.github/workflows/ci-cd.yml`:

```yaml
on:
  push:
    branches: [ main, develop ]  # 添加或删除分支
  pull_request:
    branches: [ main, develop ]
  workflow_dispatch:  # 允许手动触发
```

### 修改 Python 版本

编辑 `.github/workflows/ci-cd.yml`:

```yaml
strategy:
  matrix:
    python-version: ['3.10', '3.11', '3.12']  # 添加或删除版本
```

### 添加新的 Step

```yaml
steps:
  - name: 我的自定义步骤
    run: |
      echo "运行我的命令"
      python my_script.py
```

## 🔒 安全最佳实践

1. **不要在代码中硬编码密钥**
   - 使用 GitHub Secrets 存储敏感信息

2. **定期更新依赖**
   - 定期运行 `pip install --upgrade -r requirements.txt`

3. **扫描漏洞**
   - CI/CD 会自动运行 Trivy 扫描
   - 检查 Security 标签页查看结果

4. **保护重要分支**
   - 设置 `main` 和 `develop` 分支保护规则
   - 要求 PR 审查和 CI 通过

## 📚 参考资料

- [GitHub Actions 文档](https://docs.github.com/en/actions)
- [Docker Hub 文档](https://docs.docker.com/)
- [Codecov 文档](https://docs.codecov.com/)

---

**最后更新**: 2026-02-11
