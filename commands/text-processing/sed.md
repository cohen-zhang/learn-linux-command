# sed - 流编辑器

`sed` (Stream Editor) 是一个强大的非交互式文本编辑器，可以对文件或管道中的文本进行复杂的查找和替换操作。

## 📖 语法

```bash
sed [选项] '命令' [文件...]
```

## 🔧 常用选项

| 选项 | 说明 |
|------|------|
| `-n` | 静默模式，只显示处理过的行 |
| `-i` | 直接修改原文件 |
| `-e` | 添加多个编辑命令 |
| `-f` | 从文件中读取命令 |
| `-r` | 使用扩展正则表达式 |

## 🔧 常用命令

| 命令 | 说明 |
|------|------|
| `s/pattern/replacement/` | 替换 |
| `d` | 删除行 |
| `p` | 打印行 |
| `a\text` | 在行后追加文本 |
| `i\text` | 在行前插入文本 |
| `c\text` | 替换整行 |

## 💡 使用示例

### 1. 基本替换
```bash
# 将文件中的 "old" 替换为 "new"
sed 's/old/new/' file.txt
```

### 2. 全局替换
```bash
# 替换每行中的所有匹配项
sed 's/old/new/g' file.txt
```

### 3. 直接修改文件
```bash
# 直接修改原文件
sed -i 's/old/new/g' file.txt

# 创建备份并修改
sed -i.backup 's/old/new/g' file.txt
```

### 4. 使用正则表达式
```bash
# 替换数字
sed 's/[0-9]\+/NUMBER/g' file.txt

# 替换邮箱
sed 's/[a-zA-Z0-9._%+-]\+@[a-zA-Z0-9.-]\+\.[a-zA-Z]\{2,\}/EMAIL/g' file.txt
```

### 5. 删除行
```bash
# 删除空行
sed '/^$/d' file.txt

# 删除包含特定文本的行
sed '/error/d' logfile.txt

# 删除行号范围
sed '5,10d' file.txt
```

### 6. 打印特定行
```bash
# 打印第5行
sed -n '5p' file.txt

# 打印包含 "error" 的行
sed -n '/error/p' file.txt

# 打印行号范围
sed -n '10,20p' file.txt
```

### 7. 插入和追加文本
```bash
# 在行前插入
sed '1i\# This is a header' file.txt

# 在行后追加
sed '$a\# End of file' file.txt

# 在匹配行后追加
sed '/pattern/a\New line after pattern' file.txt
```

### 8. 多个命令
```bash
# 使用分号分隔
sed 's/old/new/g; /error/d' file.txt

# 使用 -e 选项
sed -e 's/old/new/g' -e '/error/d' file.txt

# 从文件读取命令
echo -e "s/old/new/g\n/error/d" > commands.sed
sed -f commands.sed file.txt
```

### 9. 高级替换
```bash
# 引用匹配内容
sed 's/\([0-9]\+\)/Number: \1/g' file.txt

# 大小写转换
sed 's/\b\w/\U&/g' file.txt  # 首字母大写
```

### 10. 地址范围
```bash
# 只在特定行范围内操作
sed '10,20s/old/new/g' file.txt

# 从匹配行开始到文件末尾
sed '/START/,/END/s/old/new/g' file.txt
```

## 🏆 最佳实践

### 1. 配置文件修改
```bash
# 修改配置文件
sed -i 's/^#Port 22/Port 2222/' /etc/ssh/sshd_config

# 启用服务
sed -i 's/^#\(autostart.*\)/\1/' /etc/service.conf
```

### 2. 日志处理
```bash
# 清理日志中的敏感信息
sed 's/password=[^ ]*/password=*****/g' app.log

# 格式化日志输出
sed 's/\([0-9]\{4\}-[0-9]\{2\}-[0-9]\{2\}\)/[\1]/g' logfile.txt
```

### 3. 代码格式化
```bash
# 添加分号到行末
sed 's/$/;/' code.js

# 移除行末空格
sed 's/[[:space:]]*$//' file.txt

# 格式化 CSV 文件
sed 's/,/ | /g' data.csv
```

### 4. 批量文件处理
```bash
# 批量修改多个文件
find . -name "*.txt" -exec sed -i 's/old/new/g' {} \;

# 重命名文件
ls *.txt | sed 's/\(.*\)\.txt/mv "\1.txt" "\1.bak"/' | sh
```

### 5. HTML 处理
```bash
# 提取链接
sed -n 's/.*href="\([^"]*\)".*/\1/p' index.html

# 移除 HTML 标签
sed 's/<[^>]*>//g' file.html
```

### 6. 数据转换
```bash
# 转换日期格式
sed 's/\([0-9]\{2\}\)\/\([0-9]\{2\}\)\/\([0-9]\{4\}\)/\3-\1-\2/g' dates.txt

# 转换编码格式
sed 's/encoding="utf-8"/encoding="iso-8859-1"/g' xmlfile.xml
```

### 7. 系统管理
```bash
# 修改用户 shell
sed -i 's|/bin/bash|/bin/zsh|' /etc/passwd

# 清理 PATH
echo $PATH | sed 's/:/\n/g'
```

### 8. 脚本集成
```bash
#!/bin/bash
# 使用 sed 处理文本
process_file() {
    sed -e 's/old/new/g' \
        -e '/^#/d' \
        -e '/^$/d' \
        "$1"
}

# 处理所有 .txt 文件
for file in *.txt; do
    process_file "$file" > "${file}.processed"
done
```

## ⚠️ 注意事项

1. **备份文件**：使用 `-i` 时建议创建备份
2. **正则表达式**：基本正则表达式和扩展正则表达式的语法不同
3. **特殊字符**：需要转义特殊字符
4. **内存使用**：处理大文件时注意内存使用
5. **原地修改**：`-i` 会直接修改原文件，操作不可逆

## 🔗 相关命令

- `awk` - 文本处理工具
- `grep` - 文本搜索工具
- `tr` - 字符转换工具
- `cut` - 截取文本字段
- `perl` - 强大的文本处理语言

## 📚 学习路径

1. 掌握基本替换：`sed 's/old/new/' file`
2. 学习常用选项：`-i`, `-n`, `-e`
3. 理解地址和范围
4. 掌握正则表达式
5. 学习高级命令和应用

## 🎯 实际应用场景

- **配置文件修改**：自动化配置管理
- **日志处理**：清理和格式化日志
- **代码重构**：批量修改代码
- **数据转换**：格式转换和清理

## 🎯 如果只记这一条命令

**最核心用法**: `sed 's/old/new/g' filename`
- **用途**: 在文件中进行文本替换，将old替换为new
- **为什么**: 这是最常用的文本替换命令，可以批量修改文件内容
- **示例**: 
  ```bash
  sed 's/192.168.1.1/10.0.0.1/g' config.txt
  # 将配置文件中的IP地址从192.168.1.1替换为10.0.0.1
  ```
