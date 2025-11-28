from ai_api import generate_todo_from_image
from database_api import init_database, add_todos_from_list, get_all_todos, delete_all_todos

# 测试函数
def test_full_flow():
    """
    测试完整的功能流程：从照片生成待办事项并存储到数据库
    """
    # 初始化数据库
    db_path = "test_todolist.db"
    init_database(db_path)
    
    # 首先清空数据库
    delete_all_todos(db_path)
    
    # 测试从照片生成待办事项（这里使用一个不存在的照片路径，应该会返回空列表）
    # 注意：在实际使用中，应该替换为真实的照片路径
    image_path = "test.jpg"
    todo_list = generate_todo_from_image(image_path)
    
    print(f"从照片生成的待办事项: {todo_list}")
    
    # 模拟生成的待办事项（用于测试数据库功能）
    mock_todo_list = [
        {"time": "10:00", "event": "晨跑"},
        {"time": "14:00", "event": "开会"},
        {"time": "16:00", "event": "写代码"}
    ]
    
    # 将模拟的待办事项存储到数据库
    todo_ids = add_todos_from_list(mock_todo_list, db_path)
    print(f"添加的待办事项ID: {todo_ids}")
    
    # 获取所有待办事项
    all_todos = get_all_todos(db_path)
    print("所有待办事项:")
    for todo in all_todos:
        status = "已完成" if todo["completed"] else "未完成"
        print(f"ID: {todo['id']}, 时间: {todo['time']}, 事件: {todo['event']}, 状态: {status}, 创建时间: {todo['created_at']}")
    
    print("测试完成!")

if __name__ == "__main__":
    test_full_flow()
