# pwd - 显示当前工作目录

`pwd` (Print Working Directory) 命令用于显示当前工作目录的完整路径。

## 📖 语法

```bash
pwd [选项]
```

## 🔧 选项

| 选项 | 说明 |
|------|------|
| `-L` | 显示逻辑路径（默认，包含符号链接） |
| `-P` | 显示物理路径（解析符号链接） |

## 💡 使用示例

### 1. 显示当前工作目录
```bash
pwd
# 输出示例：
# /home/user/Documents/Projects
```

### 2. 显示物理路径（解析符号链接）
```bash
pwd -P
```

### 3. 显示逻辑路径（默认行为）
```bash
pwd -L
# 或者直接使用
pwd
```

### 4. 在脚本中保存当前路径
```bash
#!/bin/bash
# 获取当前工作目录
current_path=$(pwd)
echo "当前目录: $current_path"

# 切换到其他目录
cd /tmp

# 返回原始目录
cd "$current_path"
echo "返回到: $(pwd)"
```

### 5. 检查脚本执行位置
```bash
#!/bin/bash
echo "脚本文件所在目录: $(dirname "$0")"
echo "脚本执行时的工作目录: $(pwd)"
```

### 6. 结合其他命令使用
```bash
# 显示当前目录的文件列表
ls -la "$(pwd)"

# 创建以当前目录命名的文件
touch "$(pwd | tr '/' '_').txt"
```

### 7. 在提示符中显示当前目录
```bash
# 在 ~/.bashrc 中自定义提示符
export PS1='\u@\h:$(pwd)> '
# 或者使用 \w 显示相对路径
export PS1='\u@\h:\w> '
```

## 🏆 最佳实践

### 1. 在脚本中使用变量保存路径
```bash
#!/bin/bash
# 推荐：使用变量保存路径
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
echo "脚本目录: $SCRIPT_DIR"

# 不推荐：直接使用 pwd
echo "当前目录: $(pwd)"  # 每次调用都执行 pwd
```

### 2. 处理符号链接
```bash
# 创建符号链接
ln -s /home/user/Documents ~/docs

# 进入符号链接目录
cd ~/docs

# 比较逻辑路径和物理路径
echo "逻辑路径: $(pwd -L)"
echo "物理路径: $(pwd -P)"
```

### 3. 在函数中使用
```bash
# 创建函数显示目录信息
show_dir_info() {
    echo "当前目录: $(pwd)"
    echo "上级目录: $(dirname "$(pwd)")"
    echo "目录名: $(basename "$(pwd)")"
    echo "文件数量: $(ls -1 | wc -l)"
}

# 使用函数
show_dir_info
```

### 4. 跨平台兼容性
```bash
# POSIX 兼容的方式获取脚本目录
get_script_dir() {
    if [ -n "${BASH_SOURCE[0]}" ]; then
        # Bash
        (cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
    elif [ -n "$0" ]; then
        # 其他 shell
        (cd "$(dirname "$0")" && pwd)
    fi
}
```

### 5. 监控目录变化
```bash
# 记录目录变化
log_directory_change() {
    echo "$(date): $(pwd)" >> ~/.directory_log
}

# 在 ~/.bashrc 中添加
PROMPT_COMMAND="${PROMPT_COMMAND:+$PROMPT_COMMAND$'\n'}log_directory_change"
```

## ⚠️ 注意事项

1. **符号链接处理**：`-L` 和 `-P` 的区别在处理符号链接时很重要
2. **权限问题**：如果没有读取当前目录的权限，pwd 仍然可以工作
3. **shell 内置命令**：pwd 是 shell 内置命令，也有外部命令版本
4. **相对路径转换**：pwd 总是返回绝对路径

## 🔗 相关命令

- `cd` - 切换工作目录
- `ls` - 列出目录内容
- `dirname` - 获取路径的目录部分
- `basename` - 获取路径的文件名部分
- `realpath` - 显示规范化的绝对路径

## 📚 学习路径

1. 掌握基本用法：`pwd`
2. 理解符号链接的区别：`pwd -L` vs `pwd -P`
3. 学习在脚本中的应用
4. 掌握路径处理函数
5. 理解与 `cd` 命令的关系

## 🎯 实际应用场景

- **脚本编写**：获取脚本执行路径
- **日志记录**：记录操作发生的目录
- **环境检查**：确认当前工作环境
- **路径处理**：在程序中处理文件路径

## 🎯 如果只记这一条命令

**最核心用法**: `pwd`
- **用途**: 显示当前工作目录的完整路径
- **为什么**: 这是最基础的定位命令，当你迷路时能快速知道在哪里
- **示例**: 
  ```bash
  pwd
  # 显示当前所在目录的完整路径，如：/home/username/documents
  ```
