@echo off
echo 正在启动AI待办事项生成器...
echo 访问地址: http://localhost:5000

rem 使用绝对路径运行Python应用
D:\todolist+aivl\venv\Scripts\python.exe app.py 2>nul || python app.py

pause