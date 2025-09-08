# cat - 连接文件并打印到标准输出

`cat` (Concatenate) 命令用于查看文件内容、连接多个文件以及创建新文件。

## 📖 语法

```bash
cat [选项] [文件...]
```

## 🔧 常用选项

| 选项 | 说明 |
|------|------|
| `-n` | 显示行号 |
| `-b` | 显示行号（空白行不编号） |
| `-s` | 压缩连续的空白行 |
| `-E` | 在行末显示 $ 符号 |
| `-T` | 将制表符显示为 ^I |
| `-v` | 显示非打印字符 |
| `-A` | 相当于 `-vET` |

## 💡 使用示例

### 1. 查看文件内容
```bash
cat file.txt
```

### 2. 显示行号
```bash
cat -n file.txt
```

### 3. 显示非打印字符
```bash
cat -A file.txt
```

### 4. 连接多个文件
```bash
cat file1.txt file2.txt
```

### 5. 创建新文件
```bash
cat > newfile.txt
# 输入内容后按 Ctrl+D 保存
```

### 6. 追加内容到文件
```bash
cat >> existing_file.txt
# 输入内容后按 Ctrl+D 追加
```

### 7. 从标准输入读取
```bash
echo "Hello World" | cat
```

### 8. 压缩空白行
```bash
cat -s file_with_spaces.txt
```

### 9. 显示制表符
```bash
cat -T file.txt
```

### 10. 合并文件
```bash
# 合并多个文件为一个
cat part1.txt part2.txt part3.txt > combined.txt

# 合并并添加分隔符
echo "--- Part 1 ---" > combined.txt
cat part1.txt >> combined.txt
echo "--- Part 2 ---" >> combined.txt
cat part2.txt >> combined.txt
```

## 🏆 最佳实践

### 1. 查看配置文件
```bash
# 查看系统配置文件
cat /etc/passwd

# 查看网络配置
cat /etc/hosts

# 查看 SSH 配置
cat ~/.ssh/config
```

### 2. 创建简单文件
```bash
# 创建 Python 脚本
cat > hello.py << 'EOF'
#!/usr/bin/env python3
print("Hello, World!")
EOF

# 创建配置文件
cat > config.ini << 'EOF'
[database]
host=localhost
port=5432
EOF
```

### 3. 日志文件处理
```bash
# 查看最新日志
cat /var/log/syslog | tail -20

# 合并多个日志文件
cat app.log.1 app.log > combined.log

# 显示行号便于调试
cat -n error.log | grep "ERROR"
```

### 4. 文件内容检查
```bash
# 检查文件是否有内容
if [ -s file.txt ]; then
    echo "文件不为空"
    cat file.txt
else
    echo "文件为空"
fi

# 比较两个文件
cat file1.txt
echo "---"
cat file2.txt
```

### 5. 文本处理管道
```bash
# 显示前10行并编号
cat -n file.txt | head -10

# 统计单词出现次数
cat file.txt | tr ' ' '\n' | sort | uniq -c | sort -nr

# 查找特定行
cat -n file.txt | grep "error"
```

### 6. 二进制文件安全查看
```bash
# 安全查看可能包含二进制数据的文件
cat -v file.txt | head -20
```

### 7. 创建备份并修改
```bash
# 备份并创建新版本
cat config.txt > config.txt.backup
cat > config.txt << 'EOF'
# New configuration
setting1=value1
setting2=value2
EOF
```

### 8. 多文件操作
```bash
# 合并 CSV 文件（保留表头）
head -1 file1.csv > combined.csv
for file in *.csv; do
    tail -n +2 "$file" >> combined.csv
done

# 比较文件差异
cat file1.txt > /tmp/file1
cat file2.txt > /tmp/file2
diff /tmp/file1 /tmp/file2
```

## ⚠️ 注意事项

1. **大文件问题**：cat 会一次性加载整个文件到内存
2. **二进制文件**：查看二进制文件会显示乱码
3. **权限问题**：需要读取文件的权限
4. **重定向**：`>` 会覆盖文件，`>>` 会追加内容
5. **标准输入**：如果不指定文件，cat 会从标准输入读取

## 🔗 相关命令

- `more` - 分页显示文件内容
- `less` - 增强的分页显示工具
- `head` - 显示文件开头内容
- `tail` - 显示文件结尾内容
- `tac` - 反向显示文件内容

## 📚 学习路径

1. 掌握基本用法：`cat file.txt`
2. 学习显示选项：`-n`, `-A`, `-s`
3. 理解文件连接和重定向
4. 掌握在脚本中的应用
5. 学习最佳实践和安全使用

## 🎯 实际应用场景

- **配置文件查看**：检查系统和应用程序配置
- **日志分析**：查看和分析日志文件
- **文件合并**：连接多个文件为一个
- **脚本编写**：创建和修改文本文件

## 🎯 如果只记这一条命令

**最核心用法**: `cat filename`
- **用途**: 查看文件内容，将文件内容输出到终端
- **为什么**: 这是最基础的文件查看命令，简单直接
- **示例**: 
  ```bash
  cat /etc/hosts
  # 查看hosts文件的内容
  ```
