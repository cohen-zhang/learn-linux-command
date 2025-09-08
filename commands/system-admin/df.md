# df - 显示磁盘空间使用情况

`df` (Disk Free) 命令用于显示文件系统的磁盘空间使用情况，是系统管理员监控磁盘空间的重要工具。

## 📖 语法

```bash
df [选项] [文件系统...]
```

## 🔧 常用选项

| 选项 | 说明 |
|------|------|
| `-h` | 以人类可读的格式显示 |
| `-i` | 显示inode使用情况 |
| `-T` | 显示文件系统类型 |
| `-a` | 显示所有文件系统（包括虚拟文件系统） |
| `-t 类型` | 只显示指定类型的文件系统 |
| `-x 类型` | 排除指定类型的文件系统 |
| `--total` | 显示总计 |

## 💡 使用示例

### 1. 显示磁盘使用情况（人类可读格式）
```bash
df -h
# 输出示例：
# Filesystem      Size  Used Avail Use% Mounted on
# /dev/sda1        50G   25G   23G  52% /
# tmpfs           1.9G     0  1.9G   0% /tmp
# /dev/sdb1       100G   60G   38G  62% /home
```

### 2. 显示所有文件系统
```bash
df -a
```

### 3. 显示文件系统类型
```bash
df -hT
# 输出示例：
# Filesystem     Type      Size  Used Avail Use% Mounted on
# /dev/sda1      ext4       50G   25G   23G  52% /
# tmpfs          tmpfs     1.9G     0  1.9G   0% /tmp
```

### 4. 显示inode使用情况
```bash
df -hi
# 输出示例：
# Filesystem     Inodes IUsed IFree IUse% Mounted on
# /dev/sda1         3.2M  150K  3.0M    5% /
```

### 5. 只显示本地文件系统
```bash
df -h -x tmpfs -x devtmpfs
```

### 6. 显示特定文件系统的信息
```bash
df -h /dev/sda1
```

### 7. 显示总计
```bash
df -h --total
```

### 8. 监控磁盘空间脚本
```bash
#!/bin/bash
THRESHOLD=90

echo "=== 磁盘空间监控报告 ==="
echo "时间: $(date)"
echo ""

df -h | awk 'NR>1 {
    use_percent = substr($5, 1, length($5)-1)
    if (use_percent > '$THRESHOLD') {
        print "警告: " $1 " 使用率 " $5 " (" $4 " 可用)"
    }
}'
echo ""
echo "详细报告:"
df -h
```

### 9. 按使用率排序
```bash
df -h | sort -k5 -hr
```

### 10. 监控挂载点变化
```bash
# 显示挂载点
df -h | awk '{print $6}' | sort

# 检查特定目录的磁盘空间
df -h /home/user
```

## 🏆 最佳实践

### 1. 日常磁盘监控
```bash
# 快速查看磁盘使用情况
df -h | grep -E "(Use%|8[0-9]%|9[0-9]%|100%)"

# 查看根分区使用情况
df -h /
```

### 2. inode监控
```bash
# 检查inode使用率
df -hi | awk '$5 > 80 {print "警告: " $1 " inode使用率 " $5}'

# 查找inode使用最多的目录
find / -xdev -printf '%h\n' | sort | uniq -c | sort -k1 -nr | head -10
```

### 3. 自动化监控脚本
```bash
#!/bin/bash
# 磁盘空间告警脚本
ALERT_EMAIL="admin@example.com"
THRESHOLD=85

df -h | awk 'NR>1 && substr($5,1,length($5)-1) > '$THRESHOLD' {
    print "磁盘空间告警: " $1 " 使用率 " $5
}' | while read alert; do
    echo "$alert" | mail -s "Disk Space Alert" "$ALERT_EMAIL"
done
```

### 4. 文件系统类型分析
```bash
# 统计文件系统类型分布
df -T | awk 'NR>1 {count[$2]++} END {for(fs in count) print fs ": " count[fs]}'

# 查看大文件系统
df -hT | awk '$3 ~ /[0-9]+T|[0-9]+G/ {print $1, $3, $7}'
```

### 5. 容量规划
```bash
# 计算总可用空间
df -h --total | tail -1 | awk '{print "总可用空间: " $4}'

# 查看增长最快的分区
echo "分区增长趋势分析:"
for mount in $(df -h | awk 'NR>1 && $6 != "/" {print $6}'); do
    echo "$mount: $(df -h "$mount" | tail -1 | awk '{print $5}')"
done | sort -k2 -hr
```

### 6. 排除特定文件系统
```bash
# 只查看物理磁盘
df -h -x tmpfs -x devtmpfs -x overlay

# 查看网络文件系统
df -ht nfs,cifs
```

## ⚠️ 注意事项

1. **权限问题**：查看某些文件系统可能需要root权限
2. **虚拟文件系统**：tmpfs, devtmpfs等不会实际占用磁盘空间
3. **挂载点**：显示的是挂载点的使用情况，不是设备的总容量
4. **实时性**：显示的是缓存的数据，可能不是完全实时的

## 🔗 相关命令

- `du` - 显示目录磁盘使用情况
- `fdisk` - 磁盘分区工具
- `lsblk` - 列出块设备
- `mount` - 挂载文件系统
- `umount` - 卸载文件系统

## 📚 学习路径

1. 掌握基本用法：`df -h`
2. 理解输出字段：Filesystem, Size, Used, Avail, Use%, Mounted on
3. 学习文件系统类型：`df -T`
4. 掌握inode监控：`df -i`
5. 学习脚本集成和自动化监控

## 🎯 实际应用场景

- **磁盘空间监控**：检查磁盘使用情况和可用空间
- **容量规划**：分析存储需求和增长趋势
- **故障排查**：定位磁盘空间不足的问题
- **系统维护**：定期检查和清理磁盘空间

## 🎯 如果只记这一条命令

**最核心用法**: `df -h`
- **用途**: 以人类可读的格式显示磁盘空间使用情况
- **为什么**: 这是最直观的磁盘空间查看命令，快速了解存储状态
- **示例**: 
  ```bash
  df -h
  # 显示所有文件系统的磁盘使用情况，以GB/MB为单位
  ```
