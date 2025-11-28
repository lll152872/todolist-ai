import requests
import base64
import json
from datetime import datetime

def encode_image(image_path):
    """将图像编码为base64格式"""
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode("utf-8")

def generate_todo_from_image(image_path, model="qwen3-vl:2b", test_mode=False):
    """
    使用Ollama模型从图像生成待办事项
    :param image_path: 图像文件路径
    :param model: 使用的模型名称
    :param test_mode: 测试模式，不生成问题，直接使用'无时间'作为时间
    :return: 生成的待办事项列表，格式为 [{"time": "时间", "event": "事件"}]
    """
    try:
        # 获取当前时间
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # 编码图像
        base64_image = encode_image(image_path)
        
        # 根据测试模式调整提示词
        if test_mode:
            prompt = f"当前时间是：{current_time}。请从这张图片中提取待办事项，按照'时间 事件'的格式输出，每个待办事项占一行。如果没有明确的时间，请使用'无时间'作为时间。对于相对时间（如'明天'、'下周四'等），请转换为具体的日期时间格式。"
        else:
            prompt = f"当前时间是：{current_time}。请从这张图片中提取待办事项，按照以下规则输出：\n1. 如果能明确确定时间，按照'时间 事件'的格式输出，每个待办事项占一行\n2. 如果无法确认时间，请生成一个询问具体时间的问题，格式为'? 事件：事件内容，请问具体时间是什么？'\n3. 对于相对时间（如'明天'、'下周四'等），请转换为具体的日期时间格式。"
        
        # 构建请求数据
        payload = {
            "model": model,
            "prompt": prompt,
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
        generated_text = response_data.get("response", "")
        
        # 处理生成的文本，转换为待办事项列表
        todo_list = []
        lines = generated_text.strip().split("\n")
        for line in lines:
            line = line.strip()
            if line:
                # 分割时间和事件
                if " " in line:
                    time_part, event_part = line.split(" ", 1)
                    todo_list.append({
                        "time": time_part,
                        "event": event_part
                    })
                else:
                    # 如果没有时间，使用'无时间'作为时间
                    todo_list.append({
                        "time": "无时间",
                        "event": line
                    })
        
        return todo_list
    except Exception as e:
        print(f"生成待办事项时出错: {e}")
        return []
