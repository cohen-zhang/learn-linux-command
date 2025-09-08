# grep - 文本搜索工具

`grep` (Global Regular Expression Print) 是最强大的文本搜索工具，支持正则表达式。

## 📖 语法

```bash
grep [选项] 模式 [文件...]
```

## 🔧 常用选项

| 选项 | 说明 |
|------|------|
| `-i` | 忽略大小写 |
| `-v` | 反向匹配（显示不匹配的行） |
| `-n` | 显示行号 |
| `-c` | 只显示匹配的行数 |
| `-l` | 只显示包含匹配的文件名 |
| `-r` | 递归搜索目录 |
| `-w` | 匹配整个单词 |
| `-x` | 匹配整行 |
| `-A` | 显示匹配行之后 N 行 |
| `-B` | 显示匹配行之前 N 行 |
| `-C` | 显示匹配行前后 N 行 |

## 💡 使用示例

### 1. 基本文本搜索
```bash
grep "error" logfile.txt
```

### 2. 忽略大小写搜索
```bash
grep -i "Error" file.txt
```

### 3. 显示行号
```bash
grep -n "function" script.py
```

### 4. 递归搜索目录
```bash
grep -r "TODO" /home/user/project/
```

### 5. 匹配整个单词
```bash
grep -w "test" file.txt
```

### 6. 显示上下文
```bash
# 显示匹配行前后2行
grep -C 2 "error" logfile.txt

# 显示匹配行之后3行
grep -A 3 "function" code.py

# 显示匹配行之前3行
grep -B 3 "return" code.py
```

### 7. 反向匹配
```bash
# 显示不包含 "error" 的行
grep -v "error" logfile.txt
```

### 8. 只显示文件名
```bash
grep -l "password" *.txt
```

### 9. 统计匹配行数
```bash
grep -c "warning" *.log
```

### 10. 使用正则表达式
```bash
# 匹配邮箱地址
grep -E "[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}" file.txt

# 匹配 IP 地址
grep -E "([0-9]{1,3}\.){3}[0-9]{1,3}" logfile.txt

# 匹配日期格式
grep -E "[0-9]{4}-[0-9]{2}-[0-9]{2}" file.txt
```

## 🏆 最佳实践

### 1. 日志文件分析
```bash
# 查找错误信息
grep -i "error\|exception" /var/log/*.log

# 查找特定时间段的日志
grep "2023-12-15" /var/log/app.log

# 统计错误类型
grep -c "ERROR\|WARN\|INFO" app.log
```

### 2. 代码搜索
```bash
# 查找函数定义
grep -n "def " *.py

# 查找类定义
grep -n "class " *.java

# 查找 TODO 注释
grep -r "TODO\|FIXME\|XXX" src/
```

### 3. 配置文件检查
```bash
# 查找配置项
grep -n "port" /etc/*.conf

# 查找注释行
grep "^#" config.ini

# 查找空行
grep "^$" file.txt
```

### 4. 系统监控
```bash
# 检查进程状态
ps aux | grep -i "apache\|nginx"

# 查找网络连接
netstat -tlnp | grep ":80 "

# 检查磁盘使用
df -h | grep -E "(8[0-9]|9[0-9]|100)%"
```

### 5. 文件内容过滤
```bash
# 提取特定列数据
cat data.csv | grep "active" | cut -d',' -f2,3

# 过滤注释和空行
grep -v "^#" config.txt | grep -v "^$"

# 查找重复行
sort file.txt | uniq -d
```

### 6. 批量文件处理
```bash
# 在多个文件中搜索并替换
grep -l "old_text" *.txt | xargs sed -i 's/old_text/new_text/g'

# 查找包含特定内容的脚本
grep -l "mysql_connect" *.php

# 统计代码行数
find . -name "*.py" -exec grep -c "^[^#]" {} + | paste -sd+ | bc
```

### 7. 安全审计
```bash
# 查找密码相关内容
grep -r -i "password\|passwd" /etc/

# 查找可疑的网络活动
grep -i "connect\|listen" /var/log/auth.log

# 查找 su/sudo 使用记录
grep "sudo\|su" /var/log/auth.log
```

### 8. 性能监控
```bash
# 查找慢查询
grep -i "slow\|timeout" mysql.log

# 监控错误率
grep -c "ERROR" /var/log/app.log | awk '{print "Error rate:", $1}'
```

## ⚠️ 注意事项

1. **正则表达式**：基本正则表达式和扩展正则表达式的语法不同
2. **大文件处理**：对大文件使用时可能很慢
3. **二进制文件**：grep 会尝试处理二进制文件，使用 `--binary-files=text` 跳过
4. **编码问题**：确保文件编码与终端一致
5. **权限问题**：需要读取文件的权限

## 🔗 相关命令

- `egrep` - 扩展正则表达式版本的 grep
- `fgrep` - 快速 grep（不支持正则表达式）
- `sed` - 流编辑器
- `awk` - 文本处理工具
- `ripgrep` - 现代化的 grep 替代品

## 📚 学习路径

1. 掌握基本用法：`grep "pattern" file`
2. 学习常用选项：`-i`, `-n`, `-v`, `-r`
3. 理解上下文显示：`-A`, `-B`, `-C`
4. 掌握正则表达式
5. 学习实际应用场景

## 🎯 实际应用场景

- **日志分析**：搜索和分析系统日志
- **代码审查**：在代码库中查找特定模式
- **配置管理**：检查配置文件中的设置
- **安全审计**：查找敏感信息和可疑活动

## 🎯 如果只记这一条命令

**最核心用法**: `grep "pattern" filename`
- **用途**: 在文件中搜索包含指定模式的文本行
- **为什么**: 这是最常用的文本搜索命令，快速找到需要的内容
- **示例**: 
  ```bash
  grep "ERROR" /var/log/app.log
  # 在日志文件中搜索包含ERROR的行
  ```
