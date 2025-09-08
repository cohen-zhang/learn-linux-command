# du - 显示目录磁盘使用情况

`du` (Disk Usage) 命令用于显示目录和文件的磁盘使用情况，帮助用户分析存储空间占用。

## 📖 语法

```bash
du [选项] [文件/目录...]
```

## 🔧 常用选项

| 选项 | 说明 |
|------|------|
| `-h` | 以人类可读的格式显示 |
| `-s` | 只显示总计，不显示子目录 |
| `-a` | 显示所有文件和目录 |
| `-c` | 显示总计 |
| `-d 深度` | 显示指定深度的目录 |
| `--max-depth=N` | 限制显示深度 |
| `--exclude=模式` | 排除匹配的文件 |
| `--time` | 显示修改时间 |

## 💡 使用示例

### 1. 显示目录大小（人类可读格式）
```bash
du -h /home/user
# 输出示例：
# 4.2M	/home/user/Documents
# 156M	/home/user/Downloads
# 2.1G	/home/user/Videos
# 8.5G	/home/user
```

### 2. 显示当前目录的总大小
```bash
du -sh .
# 输出示例：
# 2.3G	.
```

### 3. 显示所有文件和目录
```bash
du -ah /home/user | head -10
```

### 4. 显示指定深度的目录结构
```bash
du -h --max-depth=1 /home/user
# 只显示一级子目录
```

### 5. 按大小排序
```bash
du -h --max-depth=1 /home/user | sort -hr
```

### 6. 显示文件数量统计
```bash
du -sh * 2>/dev/null | sort -hr
```

### 7. 排除特定文件类型
```bash
du -h --exclude="*.log" /var/log
```

### 8. 显示修改时间
```bash
du -h --time /home/user | head -5
```

### 9. 分析大文件
```bash
# 查找大于100MB的文件
find /home/user -type f -size +100M -exec du -h {} + | sort -hr

# 查找最大的文件
find . -type f -exec du -h {} + | sort -hr | head -10
```

### 10. 磁盘清理脚本
```bash
#!/bin/bash
echo "=== 磁盘使用分析 ==="
echo "时间: $(date)"
echo ""

echo "当前目录大小:"
du -sh .
echo ""

echo "子目录大小排行:"
du -h --max-depth=1 . | sort -hr | head -10
echo ""

echo "大文件列表 (>100MB):"
find . -type f -size +100M -exec du -h {} + 2>/dev/null | sort -hr
```

## 🏆 最佳实践

### 1. 快速磁盘分析
```bash
# 查看用户主目录使用情况
du -sh ~/.*

# 查看系统日志大小
du -sh /var/log/*

# 查看缓存目录大小
du -sh ~/.cache/*
```

### 2. 查找空间消耗者
```bash
# 查找最大的目录
du -h --max-depth=1 / | sort -hr | head -10

# 查找用户目录中的大文件
find /home -type f -size +500M -exec du -h {} + 2>/dev/null | sort -hr | head -5
```

### 3. 定期清理脚本
```bash
#!/bin/bash
# 自动清理脚本

# 清理旧日志文件
find /var/log -name "*.log" -mtime +30 -exec rm {} +

# 清理临时文件
find /tmp -type f -mtime +7 -exec rm {} +

# 清理用户缓存
find ~/.cache -type f -mtime +30 -exec rm {} +

echo "清理完成！"
echo "清理前磁盘使用情况:"
df -h / | tail -1
```

### 4. 存储趋势分析
```bash
# 记录历史数据
du -sh /home > ~/disk_usage_$(date +%Y%m%d).log

# 分析增长趋势
ls -la ~/disk_usage_*.log | tail -10

# 计算增长率
#!/bin/bash
PREV_SIZE=$(tail -2 ~/disk_usage_*.log | head -1 | awk '{print $1}')
CURR_SIZE=$(tail -1 ~/disk_usage_*.log | awk '{print $1}')
echo "存储增长: $PREV_SIZE -> $CURR_SIZE"
```

### 5. 排除不需要的目录
```bash
# 排除系统目录
du -h --exclude="/proc/*" --exclude="/sys/*" --exclude="/dev/*" /

# 排除隐藏目录
du -h --exclude=".*" /home/user
```

### 6. 结合其他命令使用
```bash
# 查找空目录
find . -type d -empty -exec du -sh {} +

# 统计文件类型分布
find . -type f -exec file {} + | awk -F: '{print $2}' | sort | uniq -c | sort -nr
```

### 7. 实时监控
```bash
# 监控目录大小变化
watch -n 60 "du -sh /var/log"

# 监控下载目录
watch -n 30 "du -sh ~/Downloads"
```

## ⚠️ 注意事项

1. **权限问题**：访问某些目录需要相应权限
2. **符号链接**：默认计算符号链接本身的大小，而不是目标文件
3. **硬链接**：每个硬链接都会被单独计算
4. **性能问题**：在大目录上运行可能很慢
5. **隐藏文件**：使用 `-a` 选项才会显示隐藏文件

## 🔗 相关命令

- `df` - 显示文件系统磁盘空间使用情况
- `find` - 查找文件
- `ls` - 列出目录内容
- `ncdu` - 更友好的磁盘使用分析工具
- `filelight` - 图形化磁盘分析工具

## 📚 学习路径

1. 掌握基本用法：`du -h`, `du -sh`
2. 理解深度控制：`--max-depth`
3. 学习排除选项：`--exclude`
4. 掌握排序技巧：结合 `sort`
5. 学习脚本集成和自动化分析

## 🎯 实际应用场景

- **磁盘清理**：查找大文件和目录进行清理
- **容量规划**：分析存储使用趋势
- **备份规划**：确定需要备份的数据大小
- **系统维护**：监控存储空间使用情况

## 🎯 如果只记这一条命令

**最核心用法**: `du -sh directory`
- **用途**: 显示指定目录的总大小，以人类可读的格式
- **为什么**: 这是最实用的目录大小查看命令，快速了解目录占用空间
- **示例**: 
  ```bash
  du -sh /home/user/documents
  # 显示documents目录的总大小，如：2.5G
  ```
