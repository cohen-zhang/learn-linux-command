#!/usr/bin/env python3
"""
Vim 示例文件列表工具
用于显示所有可用的 vim 练习文件
"""

import os
from pathlib import Path

def list_vim_examples():
    """列出所有 vim 示例文件"""
    examples_dir = Path(__file__).parent.parent / "commands" / "text-processing" / "vim_examples"
    
    if not examples_dir.exists():
        print("错误：找不到 vim 示例目录")
        return
    
    print("📚 Vim 命令练习文件集合")
    print("=" * 50)
    
    # 读取 README 文件
    readme_file = examples_dir / "README.md"
    if readme_file.exists():
        with open(readme_file, 'r', encoding='utf-8') as f:
            content = f.read()
            # 提取文件说明部分
            lines = content.split('\n')
            for line in lines:
                if line.strip().startswith('- `') and '` - ' in line:
                    print(line.strip())
    
    print("\n🚀 使用方法")
    print("1. 使用 vim 打开任意示例文件")
    print("2. 按照文件中的注释和提示进行练习")
    print("3. 尝试不同的 vim 命令和操作")
    print("4. 保存修改或使用 :q! 退出不保存")
    
    print("\n💡 练习建议")
    print("- 从基础操作开始，逐步学习高级功能")
    print("- 每个操作都要理解其工作原理")
    print("- 多练习，熟能生巧")
    print("- 结合 vim 帮助文档学习")

if __name__ == "__main__":
    list_vim_examples()
