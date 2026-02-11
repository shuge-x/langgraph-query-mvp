from typing import TypedDict, List, Dict, Optional, Any
from pydantic import BaseModel, Field

# 意图结构
class Intent(BaseModel):
    query_type: str = Field(description="查询类型：count/sum/avg/trend/rank/filter")
    metrics: List[str] = Field(default_factory=list, description="需要计算的指标")
    dimensions: List[str] = Field(default_factory=list, description="分组维度")
    filters: Dict[str, Any] = Field(default_factory=dict, description="过滤条件")
    sort: Optional[Dict[str, str]] = Field(default=None, description="排序")
    limit: int = Field(default=10, description="返回条数")

# Schema 片段
class ColumnInfo(BaseModel):
    table: str = Field(description="表名")
    name: str = Field(description="字段名")
    data_type: str = Field(description="数据类型")
    description: str = Field(description="字段说明")

class TableInfo(BaseModel):
    name: str = Field(description="表名")
    description: str = Field(description="表说明")
    columns: List[ColumnInfo] = Field(default_factory=list, description="字段列表")

# LangGraph 状态（支持多轮对话）
class QueryState(TypedDict):
    # 输入
    user_query: str
    conversation_history: List[Dict]  # 历史对话记录

    # Context Agent 输出（多轮对话）
    context: Optional[Dict]  # 当前上下文信息

    # Intent Agent 输出
    intent: Optional[Dict]
    entities: List[str]

    # Schema Agent 输出
    relevant_tables: List[str]
    relevant_columns: List[Dict]
    table_relationships: List[Dict]

    # SQL Agent 输出
    generated_sql: str
    sql_explanation: str

    # Executor Agent 输出
    execution_result: Optional[List[Dict]]
    execution_time: float
    execution_error: Optional[str]

    # Explanation Agent 输出（MVP 可选）
    final_explanation: str

    # 流程控制
    current_step: str
