#!/usr/bin/env python3
"""
Linux 命令搜索工具
用于快速查找和显示命令信息
"""

import json
import sys
import os
from pathlib import Path

class CommandSearch:
    def __init__(self):
        self.data_file = Path(__file__).parent.parent / "data" / "commands_index.json"
        self.commands_dir = Path(__file__).parent.parent / "commands"

    def load_index(self):
        """加载命令索引"""
        try:
            with open(self.data_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"错误：找不到索引文件 {self.data_file}")
            return None
        except json.JSONDecodeError:
            print(f"错误：索引文件格式错误 {self.data_file}")
            return None

    def search_commands(self, query):
        """搜索命令"""
        data = self.load_index()
        if not data:
            return

        results = []
        query = query.lower()

        for category_id, category in data['categories'].items():
            for cmd_id, cmd_info in category['commands'].items():
                # 搜索命令名、描述和标签
                searchable_text = f"{cmd_id} {cmd_info['name']} {cmd_info['description']} {' '.join(cmd_info.get('tags', []))}".lower()

                if query in searchable_text:
                    results.append({
                        'category': category['name'],
                        'command': cmd_id,
                        'name': cmd_info['name'],
                        'description': cmd_info['description'],
                        'difficulty': cmd_info['difficulty'],
                        'tags': cmd_info.get('tags', [])
                    })

        return results

    def display_results(self, results):
        """显示搜索结果"""
        if not results:
            print("未找到匹配的命令")
            return

        print(f"\n找到 {len(results)} 个匹配的命令：\n")

        for result in results:
            print(f"📁 {result['category']}")
            print(f"🔧 {result['command']} - {result['description']}")
            print(f"📊 难度: {result['difficulty']}")
            if result['tags']:
                print(f"🏷️  标签: {', '.join(result['tags'])}")
            print("-" * 50)

    def show_command_details(self, command):
        """显示命令详细信息"""
        # 查找命令文件
        for category_dir in self.commands_dir.iterdir():
            if category_dir.is_dir():
                cmd_file = category_dir / f"{command}.md"
                if cmd_file.exists():
                    print(f"\n📖 {command} 命令详情：\n")
                    print("=" * 60)
                    try:
                        with open(cmd_file, 'r', encoding='utf-8') as f:
                            content = f.read()
                            # 只显示前 1000 个字符，避免输出过长
                            if len(content) > 1000:
                                print(content[:1000] + "...\n")
                                print(f"💡 完整文档请查看: {cmd_file}")
                            else:
                                print(content)
                    except Exception as e:
                        print(f"读取文件错误: {e}")
                    return

        print(f"未找到命令 '{command}' 的详细文档")

    def show_categories(self):
        """显示所有分类"""
        data = self.load_index()
        if not data:
            return

        print("\n📂 可用的命令分类：\n")

        for category_id, category in data['categories'].items():
            print(f"📁 {category['name']} ({category_id})")
            print(f"   {category['description']}")
            cmd_count = len(category['commands'])
            print(f"   包含 {cmd_count} 个命令\n")

    def interactive_mode(self):
        """交互模式"""
        print("🐧 Linux 命令学习搜索工具")
        print("=" * 40)

        while True:
            print("\n选择操作:")
            print("1. 搜索命令")
            print("2. 查看命令详情")
            print("3. 显示所有分类")
            print("4. 退出")

            choice = input("\n请选择 (1-4): ").strip()

            if choice == '1':
                query = input("请输入搜索关键词: ").strip()
                if query:
                    results = self.search_commands(query)
                    self.display_results(results)

            elif choice == '2':
                command = input("请输入命令名: ").strip()
                if command:
                    self.show_command_details(command)

            elif choice == '3':
                self.show_categories()

            elif choice == '4':
                print("再见！")
                break

            else:
                print("无效选择，请重新输入")

def main():
    if len(sys.argv) < 2:
        # 交互模式
        search = CommandSearch()
        search.interactive_mode()
    else:
        # 命令行模式
        search = CommandSearch()

        if sys.argv[1] == 'search':
            if len(sys.argv) < 3:
                print("用法: python search_commands.py search <关键词>")
                sys.exit(1)
            query = sys.argv[2]
            results = search.search_commands(query)
            search.display_results(results)

        elif sys.argv[1] == 'show':
            if len(sys.argv) < 3:
                print("用法: python search_commands.py show <命令名>")
                sys.exit(1)
            command = sys.argv[2]
            search.show_command_details(command)

        elif sys.argv[1] == 'categories':
            search.show_categories()

        else:
            print("用法:")
            print("  python search_commands.py search <关键词>    # 搜索命令")
            print("  python search_commands.py show <命令名>      # 显示命令详情")
            print("  python search_commands.py categories          # 显示分类")
            print("  python search_commands.py                     # 交互模式")

if __name__ == "__main__":
    main()
