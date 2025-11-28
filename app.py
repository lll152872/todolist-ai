from flask import Flask, render_template, request, redirect, url_for, flash
from ai_api import generate_todo_from_image
from database_api import init_database, add_todos_from_list, get_all_todos, update_todo, delete_todo
import os

# 创建Flask应用
app = Flask(__name__)

# 设置密钥，用于flash消息
app.secret_key = 'your-secret-key'

# 配置文件上传
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB

# 确保上传目录存在
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# 初始化数据库
init_database()

# 支持的AI模型类型
AI_MODEL_TYPES = [
    {'value': 'ollama', 'name': 'Ollama (Qwen3-VL)'}
]

def allowed_file(filename):
    """
    检查文件是否允许上传
    :param filename: 文件名
    :return: 是否允许上传
    """
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    """
    首页，显示待办事项列表和照片上传表单
    """
    todos = get_all_todos()
    return render_template('index.html', todos=todos, ai_model_types=AI_MODEL_TYPES)

@app.route('/upload', methods=['POST'])
def upload_file():
    """
    处理照片上传
    """
    # 检查是否有文件上传
    if 'file' not in request.files:
        flash('没有选择文件')
        return redirect(request.url)
    
    file = request.files['file']
    
    # 检查文件名是否为空
    if file.filename == '':
        flash('没有选择文件')
        return redirect(request.url)
    
    # 获取选择的AI模型类型
    model_type = request.form.get('model_type', 'ollama')
    
    # 检查文件类型是否允许
    if file and allowed_file(file.filename):
        # 保存文件
        filename = file.filename
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(file_path)
        
        # 从照片生成待办事项
        todo_list = generate_todo_from_image(file_path)
        
        if todo_list:
            # 将待办事项存储到数据库
            add_todos_from_list(todo_list)
            flash(f'成功生成 {len(todo_list)} 个待办事项')
        else:
            flash('未能从照片生成待办事项')
        
        return redirect(url_for('index'))
    else:
        flash('不允许的文件类型')
        return redirect(request.url)

@app.route('/todo/<int:todo_id>/complete', methods=['POST'])
def complete_todo(todo_id):
    """
    将待办事项标记为完成
    :param todo_id: 待办事项ID
    """
    update_todo(todo_id, completed=1)
    flash('待办事项已标记为完成')
    return redirect(url_for('index'))

@app.route('/todo/<int:todo_id>/incomplete', methods=['POST'])
def incomplete_todo(todo_id):
    """
    将待办事项标记为未完成
    :param todo_id: 待办事项ID
    """
    update_todo(todo_id, completed=0)
    flash('待办事项已标记为未完成')
    return redirect(url_for('index'))

@app.route('/todo/<int:todo_id>/delete', methods=['POST'])
def delete_todo_route(todo_id):
    """
    删除待办事项
    :param todo_id: 待办事项ID
    """
    delete_todo(todo_id)
    flash('待办事项已删除')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
