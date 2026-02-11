# 技术设计文档

**项目名称**: LangGraph 智能问数 MVP  
**生成时间**: 2026-02-11  
**版本**: v1.0

---

## 1. 系统架构

### 1.1 整体架构（支持多轮对话）

```
┌─────────────────────────────────────────────────────────┐
│                     用户界面层                            │
│              (CLI / Web Interface)                       │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│                   对话管理层                             │
│              (Conversation Memory)                       │
│  - 保存历史对话                                          │
│  - 维护上下文信息                                        │
│  - 指代消解                                              │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│                   LangGraph 编排层                         │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌─────────┐  │
│  │   Intent │→ │  Schema  │→ │    SQL   │→ │Executor │  │
│  │   Agent  │  │  Agent   │  │   Agent  │  │  Agent  │  │
│  └──────────┘  └──────────┘  └──────────┘  └─────────┘  │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│                    数据访问层                             │
│                   (SQLite / ORM)                         │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│                      数据库层                             │
│              (SQLite / PostgreSQL)                       │
└─────────────────────────────────────────────────────────┘
```

### 1.2 智能体协作流程（多轮对话）

#### 单轮查询流程

```
用户输入: "统计用户总数"
    ↓
┌──────────────────────────────────────────────────────┐
│ QueryState 初始化                                      │
│   - question: "统计用户总数"                           │
│   - intent: None                                       │
│   - schema: None                                       │
│   - sql: None                                          │
│   - result: None                                       │
│   - history: []                                        │
│   - context: {}                                        │
└────────────────────┬─────────────────────────────────┘
                     │
                     ▼
┌──────────────────────────────────────────────────────┐
│ Context Agent（多轮对话）                             │
│   - 检查是否有历史对话                                  │
│   - 提取上下文信息                                    │
│   - 指代消解（"它"、"这个"等）                         │
│   - 输出: context={last_query, last_schema, ...}    │
└────────────────────┬─────────────────────────────────┘
                     │
                     ▼
┌──────────────────────────────────────────────────────┐
│ Intent Agent                                         │
│   - 分析用户意图（结合上下文）                         │
│   - 输出: intent="count", metrics=["users"]          │
└────────────────────┬─────────────────────────────────┘
                     │
                     ▼
┌──────────────────────────────────────────────────────┐
│ Schema Agent                                         │
│   - 检索相关表和字段（结合上下文）                     │
│   - 输出: schema={tables: ["users"], fields: [...]}  │
└────────────────────┬─────────────────────────────────┘
                     │
                     ▼
┌──────────────────────────────────────────────────────┐
│ SQL Agent                                            │
│   - 生成 SQL 语句（结合上下文）                        │
│   - 输出: sql="SELECT COUNT(*) FROM users"           │
└────────────────────┬─────────────────────────────────┘
                     │
                     ▼
┌──────────────────────────────────────────────────────┐
│ Executor Agent                                       │
│   - 执行 SQL 查询                                     │
│   - 返回结果                                          │
│   - 输出: result=[{"count": 5}]                      │
└────────────────────┬─────────────────────────────────┘
                     │
                     ▼
┌──────────────────────────────────────────────────────┐
│ 保存对话历史                                          │
│   - 保存到 ConversationHistory                        │
│   - 更新上下文                                        │
└────────────────────┬─────────────────────────────────┘
                     │
                     ▼
                返回给用户
```

#### 多轮对话示例

```
第 1 轮：
用户: "按城市统计用户数量"
系统: 返回各城市用户数量
    ↓
第 2 轮：
用户: "上海的"
Context Agent: 理解"上海的"指城市="上海"
系统: 返回上海的用户数量
    ↓
第 3 轮：
用户: "按年龄分组"
Context Agent: 理解要在城市="上海"的基础上按年龄分组
系统: 返回上海各年龄段的用户数量
```

---

## 2. 目录结构

```
langgraph-query-mvp/
├── agents/                      # 智能体实现
│   ├── __init__.py
│   ├── intent_agent.py          # 意图分析 Agent
│   ├── context_agent.py         # 上下文 Agent（多轮对话）
│   ├── schema_agent.py          # Schema 检索 Agent
│   ├── sql_agent.py             # SQL 生成 Agent
│   └── executor_agent.py        # 查询执行 Agent
├── models/                      # 数据模型
│   ├── __init__.py
│   ├── state.py                 # LangGraph 状态定义
│   └── conversation.py          # 对话历史模型
├── graph.py                     # LangGraph 编排
├── main.py                      # 主程序入口（待完善）
├── simple_test.py               # 简单测试
├── test.py                      # 完整测试套件
├── test_api.py                  # API 连接测试
├── start.sh                     # 开发环境启动脚本
├── quick_check.sh               # 快速验收脚本
├── PRD.md                       # 产品需求文档
├── TECH.md                      # 技术设计文档
├── ACCEPTANCE_MANUAL.md         # 验收手册
├── README.md                    # 项目说明
├── requirements.txt             # Python 依赖
└── .env.example                 # 环境变量示例
```

---

## 3. 数据模型

### 3.1 QueryState（LangGraph 状态 - 支持多轮对话）

```python
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field

class QueryState(BaseModel):
    """查询状态，在 Agent 之间传递"""
    
    question: str = Field(description="用户问题")
    intent: Optional[str] = Field(default=None, description="查询意图")
    metrics: Optional[List[str]] = Field(default=None, description="指标字段")
    dimensions: Optional[List[str]] = Field(default=None, description="维度字段")
    filters: Optional[Dict[str, Any]] = Field(default=None, description="过滤条件")
    schema: Optional[Dict[str, Any]] = Field(default=None, description="检索到的 Schema")
    sql: Optional[str] = Field(default=None, description="生成的 SQL")
    result: Optional[List[Dict[str, Any]]] = Field(default=None, description="查询结果")
    error: Optional[str] = Field(default=None, description="错误信息")
    history: List[Dict[str, Any]] = Field(default_factory=list, description="历史对话记录")
    context: Optional[Dict[str, Any]] = Field(default=None, description="当前上下文信息")
```

### 3.2 ConversationHistory（对话历史记录）

```python
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field
from datetime import datetime

class ConversationTurn(BaseModel):
    """单次对话记录"""
    
    turn_id: str = Field(description="对话轮次 ID")
    timestamp: datetime = Field(default_factory=datetime.now, description="时间戳")
    question: str = Field(description="用户问题")
    intent: Optional[str] = Field(default=None, description="意图")
    schema: Optional[Dict[str, Any]] = Field(default=None, description="Schema")
    sql: Optional[str] = Field(default=None, description="生成的 SQL")
    result: Optional[List[Dict[str, Any]]] = Field(default=None, description="查询结果")
    context: Optional[Dict[str, Any]] = Field(default=None, description="上下文")

class ConversationHistory(BaseModel):
    """对话历史管理"""
    
    conversation_id: str = Field(description="对话 ID")
    turns: List[ConversationTurn] = Field(default_factory=list, description="对话轮次列表")
    max_turns: int = Field(default=10, description="最大轮次")
    
    def add_turn(self, turn: ConversationTurn) -> None:
        """添加对话轮次"""
        self.turns.append(turn)
        if len(self.turns) > self.max_turns:
            self.turns = self.turns[-self.max_turns:]
    
    def get_recent_turns(self, count: int = 3) -> List[ConversationTurn]:
        """获取最近的对话轮次"""
        return self.turns[-count:]
    
    def get_context_summary(self) -> str:
        """获取上下文摘要"""
        if not self.turns:
            return ""
        
        summary_lines = []
        for turn in self.turns[-3:]:
            summary_lines.append(f"Q: {turn.question}")
            if turn.context:
                summary_lines.append(f"Context: {turn.context}")
        
        return "\n".join(summary_lines)
```

### 3.2 示例数据库 Schema

#### users 表
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    city TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

#### orders 表
```sql
CREATE TABLE orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    product_name TEXT,
    amount REAL,
    status TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
```

#### products 表
```sql
CREATE TABLE products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    category TEXT,
    price REAL,
    stock INTEGER
);
```

#### order_items 表
```sql
CREATE TABLE order_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,
    price REAL,
    FOREIGN KEY (order_id) REFERENCES orders(id),
    FOREIGN KEY (product_id) REFERENCES products(id)
);
```

---

## 4. API 设计

### 4.1 QueryGraph 类

```python
from langgraph.graph import StateGraph, END
from typing import TypedDict

class QueryGraph:
    """LangGraph 查询图"""
    
    def __init__(self):
        self.graph = self._build_graph()
    
    def _build_graph(self) -> StateGraph:
        """构建查询图"""
        graph = StateGraph(QueryState)
        
        # 添加节点
        graph.add_node("intent", self.intent_agent_node)
        graph.add_node("schema", self.schema_agent_node)
        graph.add_node("sql", self.sql_agent_node)
        graph.add_node("executor", self.executor_agent_node)
        
        # 添加边
        graph.set_entry_point("intent")
        graph.add_edge("intent", "schema")
        graph.add_edge("schema", "sql")
        graph.add_edge("sql", "executor")
        graph.add_edge("executor", END)
        
        return graph.compile()
    
    async def query(self, question: str) -> QueryState:
        """执行查询"""
        initial_state = QueryState(question=question)
        final_state = await self.graph.ainvoke(initial_state)
        return final_state
```

### 4.2 智能体接口

所有智能体遵循统一接口：

```python
async def agent_node(state: QueryState) -> QueryState:
    """
    Agent 节点函数
    
    Args:
        state: 当前状态
    
    Returns:
        更新后的状态
    """
    # 处理逻辑
    # ...
    return updated_state
```

---

## 5. 关键算法

### 5.1 意图识别算法

**输入**: 用户问题（"统计用户总数"）

**流程**:
1. 使用 LLM 分析问题
2. 提取查询类型（count/sum/avg/max/min）
3. 提取指标字段
4. 提取维度字段
5. 提取过滤条件

**Prompt 模板**:
```
你是一个数据分析专家。分析用户的问题，提取查询意图。

用户问题: {question}

请输出 JSON 格式:
{{
  "intent": "count|sum|avg|max|min",
  "metrics": ["字段名"],
  "dimensions": ["字段名"],
  "filters": {{"字段": "值"}}
}}
```

### 5.2 Schema 检索算法

**策略**: 关键词匹配（Phase 1）

**流程**:
1. 解析用户问题中的关键词
2. 匹配表名（基于关键词）
3. 匹配字段名（基于关键词）
4. 返回相关表的完整 Schema

**Phase 2 计划**: 引入向量检索（ChromaDB）

### 5.3 SQL 生成算法

**流程**:
1. 根据 Intent 选择 SQL 模板
2. 填充 SELECT 子句（基于 Metrics）
3. 填充 FROM 子句（基于 Schema）
4. 填充 WHERE 子句（基于 Filters）
5. 填充 GROUP BY 子句（基于 Dimensions）
6. 填充 ORDER BY 子句

**SQL 模板**:
```sql
SELECT {metrics} FROM {table} WHERE {conditions} GROUP BY {dimensions} ORDER BY {order}
```

---

## 6. 技术选型

| 技术 | 版本 | 用途 | 说明 |
|------|------|------|------|
| Python | 3.11+ | 开发语言 | |
| LangChain | 0.1+ | LLM 应用框架 | |
| LangChain OpenAI | 0.1+ | OpenAI 接口 | |
| LangGraph | 0.1+ | 智能体编排 | |
| Pydantic | 2.5+ | 数据验证 | 状态定义 |
| python-dotenv | 1.0+ | 环境变量管理 | |
| SQLparse | 0.4+ | SQL 解析 | （未使用，预留） |
| Pytest | 7.4+ | 测试框架 | |
| SQLite | 3.x | 数据库 | 开发环境 |

---

## 7. 安全设计

### 7.1 SQL 注入防护

**策略**:
- 使用参数化查询（占位符）
- 限制可执行的 SQL 类型
- SQL 语法验证（Phase 2）

**示例**:
```python
# ✅ 安全
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

# ❌ 危险
cursor.execute(f"SELECT * FROM users WHERE id = {user_id}")
```

### 7.2 API Key 管理

- 使用 `.env` 文件存储 API Key
- `.env` 文件不提交到 Git
- 生产环境使用环境变量或密钥管理服务

---

## 8. 性能优化

### 8.1 数据库优化

**Phase 2 计划**:
- 添加索引（常用查询字段）
- 查询结果缓存
- 慢查询日志

### 8.2 LLM 调用优化

- 使用流式响应（减少等待时间）
- 缓存相似问题的 SQL
- 批量处理（多用户场景）

---

## 9. 错误处理

### 9.1 错误类型

| 错误类型 | 处理方式 | 返回给用户 |
|----------|----------|------------|
| LLM API 错误 | 重试 3 次 | "查询失败，请稍后重试" |
| SQL 语法错误 | 记录日志，返回友好信息 | "生成的 SQL 有误" |
| 数据库连接错误 | 重试 1 次 | "数据库连接失败" |
| Schema 不存在 | 返回提示信息 | "未找到相关数据表" |

### 9.2 错误处理流程

```python
try:
    # LLM 调用
    result = llm.invoke(prompt)
except LLMError as e:
    logger.error(f"LLM error: {e}")
    return {"error": "查询失败，请稍后重试"}

try:
    # SQL 执行
    result = cursor.execute(sql)
except SQLiteError as e:
    logger.error(f"SQL error: {e}")
    return {"error": "数据库查询失败"}
```

---

## 10. 测试策略

### 10.1 单元测试

**覆盖范围**:
- Intent Agent: 测试不同意图识别
- Schema Agent: 测试 Schema 检索
- SQL Agent: 测试 SQL 生成
- Executor Agent: 测试查询执行

**示例**:
```python
def test_intent_agent_count():
    state = QueryState(question="统计用户总数")
    result = intent_agent_node(state)
    assert result.intent == "count"
    assert "users" in str(result.metrics)
```

### 10.2 集成测试

**测试流程**:
- 完整的智能体协作
- 端到端查询
- 错误场景

**示例**:
```python
async def test_end_to_end():
    graph = QueryGraph()
    result = await graph.query("统计用户总数")
    assert result.result is not None
    assert len(result.result) > 0
```

### 10.3 验收测试

按照 `ACCEPTANCE_MANUAL.md` 执行：

- 环境准备测试
- 模块导入测试
- API 连接测试
- 简单查询测试
- 智能体功能测试
- 完整测试套件
- 性能测试

---

## 11. 部署方案

### 11.1 开发环境

**配置**:
- Python 3.11+
- SQLite 本地数据库
- zai GLM-4.7 API

**启动**:
```bash
./start.sh
```

### 11.2 生产环境（Phase 2）

**方案**:
- Docker 容器化
- PostgreSQL 数据库
- Nginx 反向代理
- 监控和日志

**Docker Compose**:
```yaml
version: '3.8'
services:
  app:
    build: .
    ports:
      - "8000:8000"
    depends_on:
      - db
  db:
    image: postgres:15
    environment:
      POSTGRES_DB: query_db
```

---

## 12. 扩展性设计

### 12.1 插件化 Agent

**设计目标**: 添加新 Agent 不需要修改核心代码

**实现**:
```python
class BaseAgent(ABC):
    @abstractmethod
    async def process(self, state: QueryState) -> QueryState:
        pass

# 注册机制
agent_registry = {
    "intent": IntentAgent(),
    "schema": SchemaAgent(),
    "sql": SQLAgent(),
    "executor": ExecutorAgent(),
}
```

### 12.2 多数据库支持

**接口抽象**:
```python
class DatabaseAdapter(ABC):
    @abstractmethod
    async def execute(self, sql: str) -> List[Dict]:
        pass

class SQLiteAdapter(DatabaseAdapter):
    # SQLite 实现

class PostgreSQLAdapter(DatabaseAdapter):
    # PostgreSQL 实现
```

---

## 13. 风险与应对

### 13.1 技术风险

| 风险 | 影响 | 应对措施 |
|------|------|----------|
| LLM 生成 SQL 不准确 | 高 | 添加 SQL 验证 Agent |
| Schema 检索不准确 | 中 | 引入向量数据库 |
| 复杂查询性能差 | 中 | 添加查询优化 Agent |

### 13.2 业务风险

| 风险 | 影响 | 应对措施 |
|------|------|----------|
| 用户输入不规范 | 低 | 添加输入验证 |
| 查询结果不符合预期 | 中 | 支持多轮对话修正 |

---

## 14. Phase 2 规划

### 14.1 向量数据库（ChromaDB）

**目标**: 改进 Schema 检索准确性

**技术方案**:
- 使用 ChromaDB 存储 Schema 向量
- 使用 OpenAI Embeddings API
- 语义搜索替代关键词匹配

### 14.2 Validator Agent

**目标**: 验证生成的 SQL 语法

**技术方案**:
- 使用 SQLParse 解析 SQL
- 检查语法错误
- 提供错误提示

### 14.3 Optimizer Agent

**目标**: 优化 SQL 性能

**技术方案**:
- 分析查询计划
- 建议添加索引
- 重写低效 SQL

### 14.4 多轮对话

**目标**: 支持上下文查询

**技术方案**:
- 使用 LangChain Memory
- 保存历史查询
- 支持指代消解

---

## 15. 参考资源

- [LangChain 文档](https://docs.langchain.com/)
- [LangGraph 文档](https://github.com/langchain-ai/langgraph)
- [Text-to-SQL 最佳实践](https://arxiv.org/abs/2009.12689)
- [SQLite 文档](https://www.sqlite.org/docs.html)

---

**文档状态**: 已完成  
**最后更新**: 2026-02-11
