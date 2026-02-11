#!/usr/bin/env python3
"""
自动化开发流程框架 - Python 版本
接收需求 → 自动执行完整的开发流程
"""

import os
import sys
import subprocess
import json
import shutil
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional


class Colors:
    """终端颜色"""
    RED = '\033[0;31m'
    GREEN = '\033[0;32m'
    YELLOW = '\033[1;33m'
    BLUE = '\033[0;34m'
    CYAN = '\033[0;36m'
    NC = '\033[0m'


class Logger:
    """日志记录器"""
    
    def __init__(self, log_dir: str):
        self.log_dir = Path(log_dir)
        self.log_dir.mkdir(parents=True, exist_ok=True)
        self.log_file = self.log_dir / f"autodev_{datetime.now():%Y%m%d_%H%M%S}.log"
        
    def log(self, message: str, color: str = Colors.NC):
        """记录日志"""
        formatted = f"{color}{message}{Colors.NC}"
        print(formatted)
        with open(self.log_file, 'a', encoding='utf-8') as f:
            f.write(message + '\n')
    
    def step(self, message: str):
        """记录步骤"""
        self.log(f"\n{'='*40}\n  {message}\n{'='*40}\n", Colors.BLUE)
    
    def success(self, message: str):
        """成功日志"""
        self.log(f"✓ {message}", Colors.GREEN)
    
    def error(self, message: str):
        """错误日志"""
        self.log(f"✗ {message}", Colors.RED)
    
    def warning(self, message: str):
        """警告日志"""
        self.log(f"⚠ {message}", Colors.YELLOW)
    
    def info(self, message: str):
        """信息日志"""
        self.log(f"ℹ {message}", Colors.CYAN)


class AutoDevFramework:
    """自动化开发框架"""
    
    def __init__(self, workspace_root: str):
        self.workspace_root = Path(workspace_root)
        self.state_dir = self.workspace_root / '.autodev/state'
        self.state_dir.mkdir(parents=True, exist_ok=True)
        self.logger = Logger(self.workspace_root / '.autodev/logs')
        
        self.project_name = ""
        self.project_dir = Path()
        self.branch_name = ""
        self.commit_hash = ""
        
    def save_state(self, key: str, value: str):
        """保存状态"""
        (self.state_dir / key).write_text(value)
    
    def load_state(self, key: str) -> str:
        """加载状态"""
        file = self.state_dir / key
        if file.exists():
            return file.read_text()
        return ""
    
    def run_command(self, cmd: List[str], cwd: Optional[Path] = None) -> subprocess.CompletedProcess:
        """执行命令"""
        self.logger.info(f"执行命令: {' '.join(cmd)}")
        result = subprocess.run(
            cmd,
            cwd=cwd or self.workspace_root,
            capture_output=True,
            text=True
        )
        return result
    
    # Git 操作
    def git_checkout_develop(self):
        """切换到 develop 分支"""
        self.logger.info("切换到 develop 分支...")
        
        # 检查 develop 分支是否存在
        result = self.run_command(['git', 'branch', '--list', 'develop'])
        if not result.stdout.strip():
            self.logger.warning("develop 分支不存在，从 main 创建...")
            self.run_command(['git', 'checkout', 'main'])
            self.run_command(['git', 'checkout', '-b', 'develop'])
        else:
            self.run_command(['git', 'checkout', 'develop'])
        
        self.logger.success("已在 develop 分支")
    
    def git_create_feature_branch(self, feature_name: str):
        """创建功能分支"""
        self.branch_name = f"feature/{feature_name}"
        self.logger.info(f"创建功能分支: {self.branch_name}")
        
        # 检查分支是否已存在
        result = self.run_command(['git', 'branch', '--list', self.branch_name])
        if result.stdout.strip():
            self.logger.warning(f"分支 {self.branch_name} 已存在，切换到该分支")
            self.run_command(['git', 'checkout', self.branch_name])
        else:
            self.run_command(['git', 'checkout', '-b', self.branch_name])
            self.logger.success(f"创建功能分支: {self.branch_name}")
    
    def git_commit_changes(self, message: str):
        """提交代码"""
        self.logger.info(f"提交代码: {message}")
        
        self.run_command(['git', 'add', '.'])
        result = self.run_command(['git', 'commit', '-m', message])
        
        if result.returncode == 0:
            self.commit_hash = result.stdout.strip().split()[1] if result.stdout else ""
            self.save_state('last_commit_hash', self.commit_hash)
            self.logger.success(f"提交完成")
        else:
            self.logger.warning("没有需要提交的更改")
    
    def git_push_to_remote(self):
        """推送到远程仓库"""
        result = self.run_command(['git', 'remote'])
        if not 'origin' in result.stdout:
            self.logger.warning("没有配置远程仓库")
            return
        
        self.logger.info(f"推送到远程仓库: {self.branch_name}")
        result = self.run_command(['git', 'push', '-u', 'origin', self.branch_name])
        self.logger.success("推送完成")
    
    # 文档生成
    def generate_prd(self, requirement: str):
        """生成需求文档"""
        self.logger.step("生成需求文档 (PRD.md)")
        
        prd_file = self.project_dir / 'PRD.md'
        
        content = f"""# 产品需求文档

**生成时间**: {datetime.now():%Y-%m-%d %H:%M:%S}  
**功能名称**: {self.project_name}

---

## 1. 需求背景

<需要手动补充>

## 2. 功能概述

**需求描述**:
{requirement}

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
**最后更新**: {datetime.now():%Y-%m-%d %H:%M:%S}
"""
        
        prd_file.write_text(content, encoding='utf-8')
        self.logger.success(f"PRD.md 已生成: {prd_file}")
        self.logger.info("请完善需求文档内容")
    
    def generate_tech(self):
        """生成技术设计文档"""
        self.logger.step("生成技术设计文档 (TECH.md)")
        
        tech_file = self.project_dir / 'TECH.md'
        
        content = f"""# 技术设计文档

**生成时间**: {datetime.now():%Y-%m-%d %H:%M:%S}  
**项目名称**: {self.project_name}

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
{self.project_name}/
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
{{
  "field1": "value1",
  "field2": "value2"
}}
\`\`\`

**响应**:
\`\`\`json
{{
  "code": 200,
  "message": "success",
  "data": {{
    "id": 1
  }}
}}
\`\`\`

### 4.2 GET /api/<resource>/:id

获取资源

**响应**:
\`\`\`json
{{
  "code": 200,
  "message": "success",
  "data": {{
    "id": 1,
    "field1": "value1"
  }}
}}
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
    logger.error(f"Unexpected error: {{e}}")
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
**最后更新**: {datetime.now():%Y-%m-%d %H:%M:%S}
"""
        
        tech_file.write_text(content, encoding='utf-8')
        self.logger.success(f"TECH.md 已生成: {tech_file}")
        self.logger.info("请完善技术设计文档内容")
    
    # 开发流程
    def phase_requirement(self, requirement: str):
        """阶段一：需求分析"""
        self.logger.step("阶段一：需求分析")
        
        # 创建项目目录
        self.project_name = requirement[:50].replace(' ', '-').lower().rstrip('-')
        self.project_dir = self.workspace_root / self.project_name
        
        self.project_dir.mkdir(parents=True, exist_ok=True)
        
        self.logger.info(f"项目目录: {self.project_dir}")
        
        # 生成 PRD
        self.generate_prd(requirement)
        
        # 保存状态
        self.save_state('project_name', self.project_name)
        self.save_state('project_dir', str(self.project_dir))
    
    def phase_design(self):
        """阶段二：技术设计"""
        self.logger.step("阶段二：技术设计")
        
        # 生成 TECH
        self.generate_tech()
    
    def phase_development(self):
        """阶段三：开发"""
        self.logger.step("阶段三：开发")
        
        self.logger.info("创建项目结构...")
        
        # 创建目录结构
        dirs = [
            self.project_dir / 'src' / 'api',
            self.project_dir / 'src' / 'models',
            self.project_dir / 'src' / 'services',
            self.project_dir / 'src' / 'utils',
            self.project_dir / 'tests' / 'unit',
            self.project_dir / 'tests' / 'integration',
            self.project_dir / 'scripts',
            self.project_dir / 'data',
        ]
        
        for dir_path in dirs:
            dir_path.mkdir(parents=True, exist_ok=True)
        
        # 创建 __init__.py
        init_files = [
            self.project_dir / 'src' / '__init__.py',
            self.project_dir / 'src' / 'api' / '__init__.py',
            self.project_dir / 'src' / 'models' / '__init__.py',
            self.project_dir / 'src' / 'services' / '__init__.py',
            self.project_dir / 'src' / 'utils' / '__init__.py',
            self.project_dir / 'tests' / '__init__.py',
            self.project_dir / 'tests' / 'unit' / '__init__.py',
            self.project_dir / 'tests' / 'integration' / '__init__.py',
        ]
        
        for init_file in init_files:
            init_file.touch()
        
        self.logger.success("项目结构创建完成")
        
        # 创建 requirements.txt
        req_file = self.project_dir / 'requirements.txt'
        req_content = """# 核心依赖
pydantic>=2.5.0
python-dotenv>=1.0.0

# 测试
pytest>=7.4.0
pytest-cov>=4.1.0

# 代码质量
flake8>=6.1.0
black>=23.12.0
mypy>=1.7.0
"""
        req_file.write_text(req_content)
        self.logger.success("requirements.txt 已创建")
        
        # 创建 README.md
        readme_file = self.project_dir / 'README.md'
        readme_content = f"""# {self.project_name}

## 项目简介
<简要描述项目的主要功能和目标>

## 安装

\`\`\`bash
# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Windows: venv\\Scripts\\activate

# 安装依赖
pip install -r requirements.txt
\`\`\`

## 使用方法

\`\`\`bash
python src/main.py
\`\`\`

## 测试

\`\`\`bash
pytest tests/ -v
\`\`\`

## 开发

详见 [DEVELOPMENT_WORKFLOW.md](../DEVELOPMENT_WORKFLOW.md)

## 文档

- [PRD.md](./PRD.md) - 需求文档
- [TECH.md](./TECH.md) - 技术设计
"""
        readme_file.write_text(readme_content)
        self.logger.success("README.md 已创建")
    
    def phase_testing(self):
        """阶段四：测试"""
        self.logger.step("阶段四：测试")
        
        # 创建测试示例
        test_file = self.project_dir / 'tests' / 'unit' / 'test_example.py'
        test_content = '''"""单元测试示例"""

import pytest


def test_example():
    """示例测试"""
    assert 1 + 1 == 2
'''
        test_file.write_text(test_content)
        self.logger.success("测试框架已设置")
        
        # 运行测试
        self.logger.info("运行测试...")
        result = self.run_command(
            ['python3', '-m', 'pytest', 'tests/', '-v'],
            cwd=self.project_dir
        )
        
        if result.returncode == 0:
            self.logger.success("测试通过")
        else:
            self.logger.warning("测试未通过或未安装依赖")
    
    def phase_commit(self):
        """阶段五：提交代码"""
        self.logger.step("阶段五：提交代码")
        
        # 检查是否有更改
        result = self.run_command(['git', 'status', '--porcelain'], cwd=self.project_dir)
        if not result.stdout.strip():
            self.logger.warning("没有需要提交的更改")
            return
        
        self.logger.info("当前更改:")
        result = self.run_command(['git', 'status', '--short'], cwd=self.project_dir)
        print(result.stdout)
        
        # 提交
        commit_msg = "feat: implement core functionality"
        self.git_commit_changes(commit_msg)
    
    def phase_review(self):
        """阶段六：代码审查"""
        self.logger.step("阶段六：代码审查")
        
        self.logger.info("请执行以下步骤:")
        print("  1. 检查代码规范")
        print("  2. 检查测试覆盖率")
        print("  3. 创建 Pull Request")
        print()
        
        self.logger.info("检查代码规范...")
        result = self.run_command(['flake8', 'src/'], cwd=self.project_dir)
        if result.returncode != 0:
            self.logger.warning("代码规范检查未通过")
        else:
            self.logger.success("代码规范检查通过")
    
    def run(self, requirement: str):
        """运行完整的开发流程"""
        self.logger.log(f"{'='*40}")
        self.logger.log("     自动化开发流程框架 v1.0")
        self.logger.log(f"{'='*40}")
        self.logger.log("")
        self.logger.info(f"日志文件: {self.logger.log_file}")
        
        # 检查 Git 仓库
        if not (self.workspace_root / '.git').exists():
            self.logger.warning("当前目录不是 Git 仓库")
            result = self.run_command(['git', 'init'])
            self.logger.success("Git 仓库已初始化")
        
        # 切换到 develop 并创建功能分支
        feature_name = requirement[:30].replace(' ', '-').lower()
        self.git_checkout_develop()
        self.git_create_feature_branch(feature_name)
        
        # 执行开发流程
        self.phase_requirement(requirement)
        self.phase_design()
        self.phase_development()
        self.phase_testing()
        self.phase_commit()
        self.phase_review()
        
        # 完成
        self.logger.step("开发流程完成！")
        self.logger.info(f"项目位置: {self.project_dir}")
        self.logger.info(f"分支名称: {self.branch_name}")
        self.logger.info(f"提交哈希: {self.load_state('last_commit_hash')}")
        self.logger.log("")
        self.logger.success("下一步：")
        print("  1. 完善 PRD.md 和 TECH.md")
        print("  2. 实现核心功能")
        print("  3. 编写更多测试")
        print("  4. 提交并创建 PR")
        print()
        self.logger.info(f"日志文件: {self.logger.log_file}")


def main():
    """主函数"""
    import argparse
    
    parser = argparse.ArgumentParser(description='自动化开发流程框架')
    parser.add_argument('requirement', help='需求描述')
    parser.add_argument('--workspace', default='/home/node/.openclaw/workspace', 
                        help='工作空间目录')
    
    args = parser.parse_args()
    
    framework = AutoDevFramework(args.workspace)
    framework.run(args.requirement)


if __name__ == '__main__':
    main()
