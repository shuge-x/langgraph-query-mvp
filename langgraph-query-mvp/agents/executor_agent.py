import sqlite3
import time
from typing import List, Dict, Optional
from models.state import QueryState

# 数据库初始化
def init_database(db_path: str = "query_mvp.db"):
    """初始化 SQLite 数据库"""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # 创建表
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            name VARCHAR(100),
            age INTEGER,
            city VARCHAR(100),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY,
            name VARCHAR(200),
            category VARCHAR(100),
            price DECIMAL(10, 2),
            stock INTEGER
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY,
            user_id INTEGER,
            product_name VARCHAR(200),
            amount DECIMAL(10, 2),
            status VARCHAR(50),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS order_items (
            id INTEGER PRIMARY KEY,
            order_id INTEGER,
            product_id INTEGER,
            quantity INTEGER,
            price DECIMAL(10, 2),
            FOREIGN KEY (order_id) REFERENCES orders(id),
            FOREIGN KEY (product_id) REFERENCES products(id)
        )
    """)

    # 插入示例数据
    cursor.execute("SELECT COUNT(*) FROM users")
    if cursor.fetchone()[0] == 0:
        # 插入用户数据
        users_data = [
            (1, "张三", 25, "北京"),
            (2, "李四", 30, "上海"),
            (3, "王五", 28, "广州"),
            (4, "赵六", 35, "深圳"),
            (5, "钱七", 27, "杭州")
        ]
        cursor.executemany("INSERT INTO users (id, name, age, city) VALUES (?, ?, ?, ?)", users_data)

        # 插入商品数据
        products_data = [
            (1, "iPhone 15", "电子产品", 5999.00, 100),
            (2, "MacBook Pro", "电子产品", 12999.00, 50),
            (3, "AirPods", "电子产品", 1299.00, 200),
            (4, "卫衣", "服装", 399.00, 150),
            (5, "运动鞋", "鞋帽", 699.00, 80)
        ]
        cursor.executemany("INSERT INTO products (id, name, category, price, stock) VALUES (?, ?, ?, ?, ?)", products_data)

        # 插入订单数据
        orders_data = [
            (1, 1, "iPhone 15", 5999.00, "completed", "2024-01-15 10:30:00"),
            (2, 2, "MacBook Pro", 12999.00, "completed", "2024-01-16 14:20:00"),
            (3, 1, "AirPods", 1299.00, "completed", "2024-01-17 09:15:00"),
            (4, 3, "iPhone 15", 5999.00, "pending", "2024-01-18 16:45:00"),
            (5, 4, "卫衣", 399.00, "completed", "2024-01-19 11:00:00"),
            (6, 5, "运动鞋", 699.00, "completed", "2024-01-20 15:30:00"),
            (7, 1, "MacBook Pro", 12999.00, "cancelled", "2024-01-21 10:00:00"),
            (8, 2, "iPhone 15", 5999.00, "completed", "2024-01-22 14:15:00")
        ]
        cursor.executemany(
            "INSERT INTO orders (id, user_id, product_name, amount, status, created_at) VALUES (?, ?, ?, ?, ?, ?)",
            orders_data
        )

        # 插入订单明细
        order_items_data = [
            (1, 1, 1, 1, 5999.00),
            (2, 2, 2, 1, 12999.00),
            (3, 3, 3, 1, 1299.00),
            (4, 4, 1, 1, 5999.00),
            (5, 5, 4, 1, 399.00),
            (6, 6, 5, 1, 699.00),
            (7, 7, 2, 1, 12999.00),
            (8, 8, 1, 1, 5999.00)
        ]
        cursor.executemany("INSERT INTO order_items (id, order_id, product_id, quantity, price) VALUES (?, ?, ?, ?, ?)", order_items_data)

    conn.commit()
    conn.close()
    print(f"[Executor] 数据库初始化完成：{db_path}")

def executor_agent(state: QueryState, db_path: str = "query_mvp.db") -> QueryState:
    """执行查询智能体"""
    sql = state["generated_sql"]

    # 确保数据库已初始化
    init_database(db_path)

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    start_time = time.time()

    try:
        print(f"[Executor] 执行 SQL...")
        cursor.execute(sql)
        results = cursor.fetchall()

        # 获取列名
        columns = [description[0] for description in cursor.description]

        # 转换为字典列表
        result_dicts = [dict(zip(columns, row)) for row in results]

        execution_time = (time.time() - start_time) * 1000  # 毫秒

        state["execution_result"] = result_dicts
        state["execution_time"] = round(execution_time, 2)
        state["execution_error"] = None

        print(f"[Executor] 执行成功，返回 {len(result_dicts)} 条记录，耗时 {state['execution_time']}ms")

    except Exception as e:
        execution_time = (time.time() - start_time) * 1000
        state["execution_result"] = None
        state["execution_time"] = round(execution_time, 2)
        state["execution_error"] = str(e)

        print(f"[Executor] 执行失败: {e}")

    finally:
        conn.close()

    state["current_step"] = "executor"

    return state
