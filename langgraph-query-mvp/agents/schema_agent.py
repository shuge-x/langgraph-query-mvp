from typing import Dict, List
from models.state import QueryState

# 示例 Schema（MVP 固定）
SAMPLE_SCHEMA = {
    "users": {
        "description": "用户表",
        "columns": {
            "id": {"type": "int", "description": "用户ID"},
            "name": {"type": "varchar", "description": "用户名"},
            "age": {"type": "int", "description": "年龄"},
            "city": {"type": "varchar", "description": "城市"},
            "created_at": {"type": "timestamp", "description": "创建时间"}
        }
    },
    "orders": {
        "description": "订单表",
        "columns": {
            "id": {"type": "int", "description": "订单ID"},
            "user_id": {"type": "int", "description": "用户ID"},
            "product_name": {"type": "varchar", "description": "商品名称"},
            "amount": {"type": "decimal", "description": "订单金额"},
            "status": {"type": "varchar", "description": "订单状态"},
            "created_at": {"type": "timestamp", "description": "下单时间"}
        }
    },
    "products": {
        "description": "商品表",
        "columns": {
            "id": {"type": "int", "description": "商品ID"},
            "name": {"type": "varchar", "description": "商品名称"},
            "category": {"type": "varchar", "description": "商品分类"},
            "price": {"type": "decimal", "description": "商品价格"},
            "stock": {"type": "int", "description": "库存数量"}
        }
    },
    "order_items": {
        "description": "订单明细表",
        "columns": {
            "id": {"type": "int", "description": "明细ID"},
            "order_id": {"type": "int", "description": "订单ID"},
            "product_id": {"type": "int", "description": "商品ID"},
            "quantity": {"type": "int", "description": "购买数量"},
            "price": {"type": "decimal", "description": "单价"}
        }
    }
}

# 表关系（硬编码）
TABLE_RELATIONSHIPS = [
    {
        "from_table": "orders",
        "from_column": "user_id",
        "to_table": "users",
        "to_column": "id",
        "type": "many_to_one"
    },
    {
        "from_table": "order_items",
        "from_column": "order_id",
        "to_table": "orders",
        "to_column": "id",
        "type": "many_to_one"
    },
    {
        "from_table": "order_items",
        "from_column": "product_id",
        "to_table": "products",
        "to_column": "id",
        "type": "many_to_one"
    }
]

def schema_agent(state: QueryState) -> QueryState:
    """Schema 检索智能体（MVP：简单关键词匹配）"""
    entities = state.get("entities", [])

    # 计算表匹配分数
    table_scores = {}

    for table_name, table_info in SAMPLE_SCHEMA.items():
        score = 0

        # 表名匹配
        for entity in entities:
            if entity.lower() in table_name.lower():
                score += 2

        # 表描述匹配
        for entity in entities:
            if entity.lower() in table_info["description"].lower():
                score += 1

        # 字段匹配
        for col_name, col_info in table_info["columns"].items():
            for entity in entities:
                if entity.lower() in col_name.lower():
                    score += 1
                if entity.lower() in col_info["description"].lower():
                    score += 0.5

        if score > 0:
            table_scores[table_name] = score

    # 按分数排序，取 Top 3
    sorted_tables = sorted(table_scores.items(), key=lambda x: x[1], reverse=True)
    relevant_tables = [t[0] for t in sorted_tables[:3]]

    # 收集相关字段
    relevant_columns = []
    for table in relevant_tables:
        for col_name, col_info in SAMPLE_SCHEMA[table]["columns"].items():
            relevant_columns.append({
                "table": table,
                "name": col_name,
                "data_type": col_info["type"],
                "description": col_info["description"]
            })

    # 推导表关系
    relationships = [
        rel for rel in TABLE_RELATIONSHIPS
        if rel["from_table"] in relevant_tables or rel["to_table"] in relevant_tables
    ]

    state["relevant_tables"] = relevant_tables
    state["relevant_columns"] = relevant_columns
    state["table_relationships"] = relationships
    state["current_step"] = "schema"

    print(f"[Schema Agent] 检索到表: {relevant_tables}")
    print(f"[Schema Agent] 表关系: {len(relationships)} 个")

    return state
