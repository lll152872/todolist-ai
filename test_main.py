#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试main.py的功能
"""

import subprocess
import sys

def test_main():
    """
    测试main.py的功能
    """
    print("测试main.py的功能...")
    
    # 运行main.py，使用--test参数，避免进入交互式问答流程
    result = subprocess.run(
        [sys.executable, "main.py", "test_todo.jpg", "--model", "qwen3-vl:2b", "--test", "--show"],
        capture_output=True,
        text=True,
        timeout=60
    )
    
    print(f"返回码: {result.returncode}")
    print(f"标准输出:\n{result.stdout}")
    print(f"标准错误:\n{result.stderr}")
    
    if result.returncode == 0:
        print("\n测试通过！main.py能够正常运行。")
    else:
        print("\n测试失败！main.py运行出错。")

def main():
    """
    主函数
    """
    test_main()

if __name__ == "__main__":
    main()