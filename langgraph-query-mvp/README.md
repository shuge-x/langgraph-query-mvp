# LangGraph 智能问数 MVP

基于 LangGraph 的多智能体智能问数系统 MVP 版本。

## 架构

```
用户问题
    ↓
Intent Agent (意图分析)
    ↓
Schema Agent (Schema 检索)
    ↓
SQL Agent (SQL 生成)
    ↓
Executor Agent (查询执行)
    ↓
结果返回
```

## 智能体

| 智能体 | 职责 |
|--------|------|
| **Intent Agent** | 意图识别、指标/维度提取 |
| **Schema Agent** | 语义检索相关表和字段 |
| **SQL Agent** | SQL 生成 |
| **Executor Agent** | 执行查询、返回结果 |

## 示例 Schema

- **users**: 用户表（id, name, age, city, created_at）
- **orders**: 订单表（id, user_id, product_name, amount, status, created_at）
- **products**: 商品表（id, name, category, price, stock）
- **order_items**: 订单明细表（id, order_id, product_id, quantity, price）

## 安装

```bash
pip install -r requirements.txt
```

## 运行

### 快速启动（推荐）

```bash
# 运行启动脚本
./start.sh
```

**启动脚本功能**：
- 自动检查环境
- 安装缺失依赖
- 配置环境变量
- 验证模块导入
- 初始化数据库
- 提供交互式命令

### 直接运行

```bash
# 设置 OpenAI API Key（可选，默认使用 zai GLM-4.7）
export OPENAI_API_KEY=your_key_here

# 导出 PATH（如果需要）
export PATH="$HOME/.local/bin:$PATH"

# 运行简单测试
python3 simple_test.py

# 运行完整测试套件
python3 test.py
```

## 测试查询

```
1. 统计用户总数
2. 查询订单总金额
3. 按城市统计用户数量
4. 查询最近的订单
5. 统计每个用户的订单数量
```

## MVP 局限

- 使用固定 Schema（4 张表）
- 简单关键词匹配（非向量检索）
- 无 SQL 验证和优化
- 单轮对话（无上下文）

## 验收

### 快速验收

```bash
# 运行快速验收脚本
./quick_check.sh
```

### 详细验收

参考 `ACCEPTANCE_MANUAL.md` 进行完整验收。

## 项目结构

```
langgraph-query-mvp/
├── agents/                      # 智能体实现
│   ├── __init__.py
│   ├── intent_agent.py
│   ├── schema_agent.py
│   ├── sql_agent.py
│   └── executor_agent.py
├── models/                      # 数据模型
│   ├── __init__.py
│   └── state.py
├── graph.py                     # LangGraph 编排
├── main.py                      # 主程序（未完成）
├── simple_test.py               # 简单测试
├── test.py                      # 完整测试套件
├── test_api.py                  # API 测试
├── start.sh                     # 开发环境启动脚本
├── quick_check.sh               # 快速验收脚本
├── ACCEPTANCE_MANUAL.md         # 详细验收手册
├── requirements.txt
├── .env.example
└── README.md
```

## 下一步

- [ ] 添加向量数据库（ChromaDB）
- [ ] 添加 Validator Agent（SQL 验证）
- [ ] 添加 Optimizer Agent（性能优化）
- [ ] 支持多轮对话
- [ ] 支持结果可视化
