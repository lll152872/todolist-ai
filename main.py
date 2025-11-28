from ai_api import generate_todo_from_image
import argparse
import requests
import base64
import json
from datetime import datetime

def encode_image(image_path):
    """将图像编码为base64格式"""
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode("utf-8")

def get_answer_from_ai(image_path, question, model="qwen3-vl:2b"):
    """
    向AI提问并获取回答
    :param image_path: 图像文件路径
    :param question: 要问的问题
    :param model: 使用的模型名称
    :return: AI的回答
    """
    try:
        # 获取当前时间
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # 编码图像
        base64_image = encode_image(image_path)
        
        # 构建请求数据
        payload = {
            "model": model,
            "prompt": f"当前时间是：{current_time}。请根据这张图片和用户的回答，生成最终的待办事项，格式为'时间 事件'。\n用户问题：{question}\n用户回答：",
            "images": [base64_image],
            "stream": False
        }
        
        # 发送请求到Ollama API
        response = requests.post(
            "http://localhost:11434/api/generate",
            headers={"Content-Type": "application/json"},
            data=json.dumps(payload)
        )
        
        # 解析响应
        response_data = response.json()
        return response_data.get("response", "")
    except Exception as e:
        print(f"向AI提问时出错: {e}")
        return ""

def main():
    """
    主程序，用于从照片生成待办事项
    """
    # 解析命令行参数
    parser = argparse.ArgumentParser(description="从照片生成待办事项")
    parser.add_argument("image_path", help="照片文件路径")
    parser.add_argument("--model", default="qwen3-vl:2b", help="使用的AI模型名称")
    parser.add_argument("--show", action="store_true", help="显示生成的待办事项")
    parser.add_argument("--test", action="store_true", help="测试模式，不生成问题，直接使用'无时间'作为时间")
    
    args = parser.parse_args()
    
    # 从照片生成待办事项
    print(f"正在从照片 {args.image_path} 生成待办事项...")
    todo_list = generate_todo_from_image(args.image_path, args.model, test_mode=args.test)
    
    if not todo_list:
        print("未能从照片生成待办事项")
        return
    
    # 处理AI生成的问题（非测试模式）
    final_todos = []
    for todo in todo_list:
        if not args.test and todo['time'].startswith('?'):
            # 这是一个问题，需要用户回答
            print(f"\nAI提问：{todo['event']}")
            user_answer = input("请输入您的回答：")
            
            # 向AI提问获取最终答案
            question = f"{todo['time']} {todo['event']}"
            ai_response = get_answer_from_ai(args.image_path, question, args.model)
            
            # 解析AI的回答
            if ai_response.strip():
                lines = ai_response.strip().split('\n')
                for line in lines:
                    line = line.strip()
                    if line and ' ' in line:
                        time_part, event_part = line.split(' ', 1)
                        final_todos.append({
                            "time": time_part,
                            "event": event_part
                        })
        else:
            # 这是一个确定的待办事项或测试模式
            final_todos.append(todo)
    
    # 显示生成的待办事项
    if args.show or final_todos:
        print("\n最终生成的待办事项:")
        for i, todo in enumerate(final_todos, 1):
            print(f"{i}. {todo['time']} {todo['event']}")
    
    # 生成一行接口输出，方便外部调用
    for todo in final_todos:
        print(f"{todo['time']} {todo['event']}")

if __name__ == "__main__":
    main()
