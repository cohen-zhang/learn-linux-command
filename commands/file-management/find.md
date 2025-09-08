# find - 查找文件和目录

`find` 是 Linux 系统中最强大和最常用的文件查找工具，可以根据各种条件搜索文件。

## 📖 语法

```bash
find [路径] [表达式]
```

## 🔧 常用选项和表达式

### 基本选项
| 选项 | 说明 |
|------|------|
| `-name` | 按文件名查找 |
| `-iname` | 按文件名查找（忽略大小写） |
| `-type` | 按文件类型查找 |
| `-size` | 按文件大小查找 |
| `-mtime` | 按修改时间查找 |
| `-atime` | 按访问时间查找 |
| `-exec` | 对找到的文件执行命令 |
| `-delete` | 删除找到的文件 |

### 文件类型（-type）
- `f` - 普通文件
- `d` - 目录
- `l` - 符号链接
- `c` - 字符设备
- `b` - 块设备
- `p` - 命名管道
- `s` - 套接字

## 💡 使用示例

### 1. 查找特定文件
```bash
find . -name "myfile.txt"
```

### 2. 查找特定类型的文件
```bash
find . -name "*.txt"
```

### 3. 忽略大小写查找
```bash
find . -iname "readme*"
```

### 4. 按类型查找
```bash
# 查找所有目录
find . -type d

# 查找所有普通文件
find . -type f

# 查找所有符号链接
find . -type l
```

### 5. 按大小查找
```bash
# 查找大于100MB的文件
find . -size +100M

# 查找小于1KB的文件
find . -size -1k

# 查找正好等于100字节的文件
find . -size 100c
```

### 6. 按时间查找
```bash
# 查找最近7天内修改的文件
find . -mtime -7

# 查找超过30天未访问的文件
find . -atime +30

# 查找今天修改的文件
find . -mtime 0
```

### 7. 组合条件查找
```bash
# 查找大文件（>100MB）且最近30天内修改过
find . -size +100M -mtime -30

# 查找 .tmp 文件或 .bak 文件
find . \( -name "*.tmp" -o -name "*.bak" \)
```

### 8. 执行命令处理找到的文件
```bash
# 删除所有 .tmp 文件
find . -name "*.tmp" -delete

# 更改所有 .txt 文件的权限
find . -name "*.txt" -exec chmod 644 {} \;

# 统计所有 .log 文件的总大小
find . -name "*.log" -exec wc -c {} + | tail -1
```

### 9. 查找空文件和空目录
```bash
# 查找空文件
find . -type f -empty

# 查找空目录
find . -type d -empty
```

### 10. 按权限查找
```bash
# 查找可执行文件
find . -type f -executable

# 查找具有写权限的文件
find . -writable
```

## 🏆 最佳实践

### 1. 查找并处理大文件
```bash
# 查找大于1GB的文件
find /home -size +1G -type f

# 查找并列出最大的10个文件
find . -type f -exec ls -lh {} + | sort -k5 -hr | head -10
```

### 2. 清理临时文件
```bash
# 删除7天前的临时文件
find /tmp -name "*.tmp" -mtime +7 -delete

# 删除空文件
find . -type f -empty -delete

# 删除空目录
find . -type d -empty -delete
```

### 3. 查找重复文件
```bash
# 使用 fdupes 或类似工具
fdupes -r .

# 或者使用 find 和 md5sum
find . -type f -exec md5sum {} + | sort | uniq -d
```

### 4. 批量重命名文件
```bash
# 将所有 .JPG 改为 .jpg
find . -name "*.JPG" -exec rename 's/\.JPG$/.jpg/' {} \;

# 添加前缀
find . -name "*.txt" -exec mv {} "prefix_{}" \;
```

### 5. 查找并压缩旧日志
```bash
# 压缩30天前的日志文件
find /var/log -name "*.log" -mtime +30 -exec gzip {} \;

# 查找并归档旧文件
find . -mtime +365 -exec tar -rf archive.tar {} \;
```

### 6. 权限修复
```bash
# 修复脚本文件的执行权限
find . -name "*.sh" -type f -exec chmod +x {} \;

# 修复配置文件权限
find . -name "*.conf" -type f -exec chmod 644 {} \;
```

### 7. 查找最近修改的文件
```bash
# 查找今天修改的文件
find . -mtime 0

# 查找最近1小时修改的文件
find . -mmin -60

# 查找最近修改的10个文件
find . -type f -printf '%T@ %p\n' | sort -n | tail -10 | cut -d' ' -f2-
```

### 8. 安全查找（避免权限错误）
```bash
# 忽略权限错误
find . -name "*.txt" 2>/dev/null

# 只在有权限的目录中查找
find . -readable -name "*.txt"
```

## ⚠️ 注意事项

1. **性能问题**：在根目录使用 find 可能很慢，使用具体路径
2. **权限问题**：需要适当权限访问目录
3. **递归查找**：find 默认递归查找所有子目录
4. **通配符转义**：在 shell 中使用时需要小心通配符
5. **删除操作**：使用 `-delete` 或 `-exec rm` 时要谨慎

## 🔗 相关命令

- `locate` - 快速文件查找（使用数据库）
- `which` - 查找可执行文件
- `whereis` - 查找命令位置
- `grep` - 在文件内容中查找
- `ls` - 基本文件列表

## 📚 学习路径

1. 掌握基本用法：`find . -name "pattern"`
2. 学习文件类型查找：`-type f/d/l`
3. 理解时间和大小条件：`-mtime`, `-size`
4. 掌握组合条件查找
5. 学习执行命令：`-exec`, `-delete`
6. 掌握高级应用场景

## 🎯 实际应用场景

- **系统维护**：查找和清理临时文件
- **安全审计**：查找可疑文件和权限问题
- **备份管理**：查找需要备份的文件
- **磁盘清理**：查找大文件和重复文件

## 🎯 如果只记这一条命令

**最核心用法**: `find /path -name "*.txt"`
- **用途**: 在指定路径下查找指定名称的文件
- **为什么**: 这是最常用的文件查找命令，可以快速定位文件
- **示例**: 
  ```bash
  find /home -name "*.log"
  # 在home目录下查找所有.log文件
  ```
