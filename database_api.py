import sqlite3
import os

def init_database(db_path="todolist.db"):
    """
    初始化数据库，创建待办事项表
    :param db_path: 数据库文件路径
    """
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # 创建待办事项表
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS todos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        time TEXT NOT NULL,
        event TEXT NOT NULL,
        completed INTEGER DEFAULT 0,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    ''')
    
    conn.commit()
    conn.close()

def add_todo(time, event, db_path="todolist.db"):
    """
    添加新的待办事项
    :param time: 时间
    :param event: 事件
    :param db_path: 数据库文件路径
    :return: 添加的待办事项ID
    """
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute(
        "INSERT INTO todos (time, event) VALUES (?, ?)",
        (time, event)
    )
    
    todo_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    return todo_id

def add_todos_from_list(todo_list, db_path="todolist.db"):
    """
    从待办事项列表中批量添加待办事项
    :param todo_list: 待办事项列表，格式为 [{"time": "时间", "event": "事件"}]
    :param db_path: 数据库文件路径
    :return: 添加的待办事项ID列表
    """
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    todo_ids = []
    for todo in todo_list:
        cursor.execute(
            "INSERT INTO todos (time, event) VALUES (?, ?)",
            (todo["time"], todo["event"])
        )
        todo_ids.append(cursor.lastrowid)
    
    conn.commit()
    conn.close()
    
    return todo_ids

def get_all_todos(db_path="todolist.db"):
    """
    获取所有待办事项
    :param db_path: 数据库文件路径
    :return: 待办事项列表，格式为 [{"id": id, "time": "时间", "event": "事件", "completed": 0/1, "created_at": "创建时间"}]
    """
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute("SELECT id, time, event, completed, created_at FROM todos ORDER BY created_at DESC")
    todos = cursor.fetchall()
    
    conn.close()
    
    # 转换为字典列表
    todo_list = []
    for todo in todos:
        todo_list.append({
            "id": todo[0],
            "time": todo[1],
            "event": todo[2],
            "completed": todo[3],
            "created_at": todo[4]
        })
    
    return todo_list

def get_todo_by_id(todo_id, db_path="todolist.db"):
    """
    根据ID获取待办事项
    :param todo_id: 待办事项ID
    :param db_path: 数据库文件路径
    :return: 待办事项字典，格式为 {"id": id, "time": "时间", "event": "事件", "completed": 0/1, "created_at": "创建时间"}，如果不存在则返回None
    """
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute(
        "SELECT id, time, event, completed, created_at FROM todos WHERE id = ?",
        (todo_id,)
    )
    todo = cursor.fetchone()
    
    conn.close()
    
    if todo:
        return {
            "id": todo[0],
            "time": todo[1],
            "event": todo[2],
            "completed": todo[3],
            "created_at": todo[4]
        }
    else:
        return None

def update_todo(todo_id, time=None, event=None, completed=None, db_path="todolist.db"):
    """
    更新待办事项
    :param todo_id: 待办事项ID
    :param time: 新的时间（可选）
    :param event: 新的事件（可选）
    :param completed: 新的完成状态（可选，0为未完成，1为已完成）
    :param db_path: 数据库文件路径
    :return: 是否更新成功
    """
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # 构建更新语句
    update_fields = []
    update_values = []
    
    if time is not None:
        update_fields.append("time = ?")
        update_values.append(time)
    
    if event is not None:
        update_fields.append("event = ?")
        update_values.append(event)
    
    if completed is not None:
        update_fields.append("completed = ?")
        update_values.append(completed)
    
    if not update_fields:
        conn.close()
        return False  # 没有需要更新的字段
    
    # 添加WHERE子句
    update_values.append(todo_id)
    
    # 执行更新
    cursor.execute(
        f"UPDATE todos SET {', '.join(update_fields)} WHERE id = ?",
        tuple(update_values)
    )
    
    # 检查是否有行被更新
    if cursor.rowcount > 0:
        conn.commit()
        conn.close()
        return True
    else:
        conn.close()
        return False

def delete_todo(todo_id, db_path="todolist.db"):
    """
    删除待办事项
    :param todo_id: 待办事项ID
    :param db_path: 数据库文件路径
    :return: 是否删除成功
    """
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute(
        "DELETE FROM todos WHERE id = ?",
        (todo_id,)
    )
    
    # 检查是否有行被删除
    if cursor.rowcount > 0:
        conn.commit()
        conn.close()
        return True
    else:
        conn.close()
        return False

def delete_all_todos(db_path="todolist.db"):
    """
    删除所有待办事项
    :param db_path: 数据库文件路径
    :return: 是否删除成功
    """
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute("DELETE FROM todos")
    conn.commit()
    conn.close()
    
    return True

# 测试代码
if __name__ == "__main__":
    # 初始化数据库
    init_database()
    
    # 测试添加待办事项
    todo_id = add_todo("14:00", "开会")
    print(f"添加的待办事项ID: {todo_id}")
    
    # 测试批量添加待办事项
    todo_list = [
        {"time": "15:00", "event": "写代码"},
        {"time": "16:00", "event": "吃饭"}
    ]
    todo_ids = add_todos_from_list(todo_list)
    print(f"批量添加的待办事项ID: {todo_ids}")
    
    # 测试获取所有待办事项
    all_todos = get_all_todos()
    print("所有待办事项:")
    for todo in all_todos:
        print(todo)
    
    # 测试更新待办事项
    if update_todo(todo_id, completed=1):
        print(f"待办事项 {todo_id} 更新成功")
    else:
        print(f"待办事项 {todo_id} 更新失败")
    
    # 测试删除待办事项
    if delete_todo(todo_id):
        print(f"待办事项 {todo_id} 删除成功")
    else:
        print(f"待办事项 {todo_id} 删除失败")
    
    # 测试删除所有待办事项
    if delete_all_todos():
        print("所有待办事项删除成功")
    else:
        print("所有待办事项删除失败")
