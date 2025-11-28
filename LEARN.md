# AI待办事项生成器 - 编程新人学习指南

## 项目概述

这是一个基于AI的待办事项生成器，可以从照片中提取待办事项并存储到数据库中。项目支持多种AI模型，包括Ollama平台的Qwen3-VL模型、自定义AI模型以及GGUF格式的本地模型。

## 核心概念讲解

### 1. 抽象基类和继承

**抽象基类**是一种不能直接实例化的类，它定义了子类必须实现的接口。在这个项目中，`AIModel`就是一个抽象基类，它定义了所有AI模型都必须实现的`generate_todo_from_image`方法。

**继承**是面向对象编程中的一个重要概念，它允许一个类继承另一个类的属性和方法。在这个项目中，`OllamaAIModel`、`CustomAIModel`和`GGUFAIModel`都继承自`AIModel`抽象基类。

### 2. 工厂方法模式

**工厂方法模式**是一种创建型设计模式，它提供了一种统一的方式来创建对象，而不需要暴露对象的创建逻辑。在这个项目中，`get_ai_model`函数就是一个工厂方法，它根据传入的`model_type`参数创建不同类型的AI模型实例。

### 3. AI模型调用

项目支持三种AI模型调用方式：
- **Ollama平台**：通过HTTP API调用Ollama平台上的Qwen3-VL模型
- **自定义AI模型**：可以实现自己的AI模型调用逻辑
- **GGUF格式模型**：使用llama-cpp-python库直接加载和使用GGUF格式的本地模型

### 4. Web应用开发

项目使用Flask框架开发了一个Web应用，允许用户通过浏览器上传照片，选择AI模型，生成待办事项，并管理待办事项。

### 5. 数据库操作

项目使用SQLite数据库存储待办事项，提供了添加、查询、更新和删除待办事项的功能。

## 代码结构分析

```
todolist+aivl/
├── app.py                # Flask应用主文件
├── ai_api.py             # AI API，包含抽象基类和模型实现
├── database_api.py       # 数据库API，用于处理待办事项的存储和管理
├── main.py               # 命令行主程序
├── test.py               # 测试脚本
├── test_ai_api.py        # AI API测试脚本
├── test_gguf_model.py    # GGUF模型测试脚本
├── templates/            # 前端模板目录
│   └── index.html        # 主页面模板
├── uploads/              # 照片上传目录
└── LEARN.md              # 学习指南文档
```

## 关键函数讲解

### 1. `AIModel`抽象基类

```python
class AIModel(ABC):
    @abstractmethod
    def generate_todo_from_image(self, image_path):
        pass
```

- **用途**：定义所有AI模型必须实现的接口
- **参数**：
  - `image_path`：图像文件路径
- **返回值**：生成的待办事项列表，格式为 `[{"time": "时间", "event": "事件"}]`

### 2. `OllamaAIModel`类

```python
class OllamaAIModel(AIModel):
    def __init__(self, model_name="qwen3-vl:4b", api_url="http://localhost:11434/api/generate"):
        pass
    
    def generate_todo_from_image(self, image_path):
        pass
```

- **用途**：实现Ollama平台的AI模型调用
- **初始化参数**：
  - `model_name`：模型名称，默认为 `qwen3-vl:4b`
  - `api_url`：Ollama API地址，默认为 `http://localhost:11434/api/generate`
- **`generate_todo_from_image`方法**：
  - **参数**：`image_path` 图像文件路径
  - **返回值**：生成的待办事项列表

### 3. `CustomAIModel`类

```python
class CustomAIModel(AIModel):
    def __init__(self, api_key=None, api_url=None):
        pass
    
    def generate_todo_from_image(self, image_path):
        pass
```

- **用途**：演示如何实现自定义AI模型
- **初始化参数**：
  - `api_key`：API密钥（如果需要）
  - `api_url`：API地址
- **`generate_todo_from_image`方法**：
  - **参数**：`image_path` 图像文件路径
  - **返回值**：生成的待办事项列表（示例数据）

### 4. `GGUFAIModel`类

```python
class GGUFAIModel(AIModel):
    def __init__(self, model_path=None, n_ctx=2048, n_threads=None):
        pass
    
    def generate_todo_from_image(self, image_path):
        pass
```

- **用途**：实现GGUF格式模型的直接调用
- **初始化参数**：
  - `model_path`：GGUF模型文件路径
  - `n_ctx`：上下文窗口大小，默认为 2048
  - `n_threads`：使用的线程数
- **`generate_todo_from_image`方法**：
  - **参数**：`image_path` 图像文件路径
  - **返回值**：生成的待办事项列表

### 5. `get_ai_model`工厂方法

```python
def get_ai_model(model_type="ollama", **kwargs):
    if model_type == "ollama":
        return OllamaAIModel(**kwargs)
    elif model_type == "custom":
        return CustomAIModel(**kwargs)
    elif model_type == "gguf":
        return GGUFAIModel(**kwargs)
    else:
        raise ValueError(f"不支持的模型类型: {model_type}")
```

- **用途**：根据模型类型创建AI模型实例
- **参数**：
  - `model_type`：模型类型，可选值：`ollama`, `custom`, `gguf`
  - `**kwargs`：模型初始化参数
- **返回值**：AI模型实例

### 6. `generate_todo_from_image`统一接口

```python
def generate_todo_from_image(image_path, model_type="ollama", **kwargs):
    ai_model = get_ai_model(model_type, **kwargs)
    return ai_model.generate_todo_from_image(image_path)
```

- **用途**：提供统一的接口来调用不同类型的AI模型
- **参数**：
  - `image_path`：图像文件路径
  - `model_type`：模型类型，可选值：`ollama`, `custom`, `gguf`
  - `**kwargs`：模型初始化参数
- **返回值**：生成的待办事项列表

### 7. 数据库API函数

```python
def init_database(db_path="todolist.db"):
    # 初始化数据库
    pass

def add_todo(time, event, db_path="todolist.db"):
    # 添加新的待办事项
    pass

def add_todos_from_list(todo_list, db_path="todolist.db"):
    # 批量添加待办事项
    pass

def get_all_todos(db_path="todolist.db"):
    # 获取所有待办事项
    pass

def update_todo(todo_id, time=None, event=None, completed=None, db_path="todolist.db"):
    # 更新待办事项
    pass

def delete_todo(todo_id, db_path="todolist.db"):
    # 删除待办事项
    pass
```

- **用途**：处理待办事项的存储和管理
- **参数**：
  - `db_path`：数据库文件路径
  - `time`：时间
  - `event`：事件
  - `todo_list`：待办事项列表
  - `todo_id`：待办事项ID
  - `completed`：完成状态
- **返回值**：根据函数不同返回不同的值，如待办事项ID、待办事项列表、布尔值等

## 如何扩展和实现自己的AI模型

### 1. 实现自定义AI模型

要实现自己的AI模型，你需要：

1. 创建一个新的类，继承自`AIModel`抽象基类
2. 实现`generate_todo_from_image`方法
3. 在`get_ai_model`工厂方法中添加对新模型类型的支持

**示例**：

```python
class MyAIModel(AIModel):
    def __init__(self, api_key):
        self.api_key = api_key
    
    def generate_todo_from_image(self, image_path):
        # 实现自己的AI模型调用逻辑
        # ...
        return todo_list

# 在get_ai_model函数中添加对my_model类型的支持
def get_ai_model(model_type="ollama", **kwargs):
    if model_type == "ollama":
        return OllamaAIModel(**kwargs)
    elif model_type == "custom":
        return CustomAIModel(**kwargs)
    elif model_type == "gguf":
        return GGUFAIModel(**kwargs)
    elif model_type == "my_model":
        return MyAIModel(**kwargs)
    else:
        raise ValueError(f"不支持的模型类型: {model_type}")
```

### 2. 使用GGUF格式模型

要使用GGUF格式模型，你需要：

1. 安装llama-cpp-python库：
   ```bash
   pip install llama-cpp-python
   ```

2. 下载GGUF格式的模型文件，例如Qwen3-VL模型

3. 在调用时指定模型路径：
   ```python
   todo_list = generate_todo_from_image(
       image_path, 
       model_type="gguf", 
       model_path="path/to/model.gguf"
   )
   ```

## 运行和测试方法

### 1. 运行Web应用

```bash
python app.py
```

然后在浏览器中访问：
```
http://127.0.0.1:5000
```

### 2. 运行命令行程序

```bash
python main.py <照片路径> [--model-type <模型类型>] [--db <数据库路径>] [--show]
```

### 3. 运行测试脚本

```bash
# 测试数据库功能
python database_api.py

# 测试AI API
python test_ai_api.py

# 测试GGUF模型
python test_gguf_model.py
```

## 学习建议

1. **从基础开始**：先学习Python基础，然后学习面向对象编程、Flask框架和SQLite数据库

2. **理解核心概念**：掌握抽象基类、继承和工厂方法模式等核心概念

3. **动手实践**：尝试修改代码，添加自己的功能，例如支持更多的AI模型或添加新的待办事项管理功能

4. **阅读文档**：阅读相关库的文档，例如Flask、llama-cpp-python等

5. **调试和测试**：学会使用调试工具和编写测试脚本，确保代码的正确性

## 总结

这个项目展示了如何使用Python和AI技术创建一个实用的待办事项生成器。通过学习这个项目，你可以了解到：

- 面向对象编程的核心概念
- 抽象基类和继承的使用
- 工厂方法模式的应用
- AI模型的调用和集成
- Web应用的开发
- 数据库操作

希望这个学习指南能够帮助你理解这个项目，并激发你进一步学习和探索的兴趣！
