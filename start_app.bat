@echo off

rem 确保当前工作目录是bat文件所在的目录
cd /d %~dp0

echo 正在启动AI待办事项生成器...
echo 请确保已安装Ollama并启动服务，且已下载qwen3-vl:2b模型
echo 访问地址: http://localhost:5000
echo 按任意键开始...
pause > nul

rem 使用python命令启动Python应用
python app.py
pause