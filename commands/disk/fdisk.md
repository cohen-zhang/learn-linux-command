# fdisk - 磁盘分区工具

`fdisk` 是Linux系统中用于创建和修改磁盘分区的命令行工具，支持MBR和GPT分区表。

## 📖 语法

```bash
fdisk [选项] 设备
fdisk -l [设备...]
```

## 🔧 常用选项

| 选项 | 说明 |
|------|------|
| `-l` | 列出所有分区表 |
| `-s 分区` | 显示分区大小（扇区数） |
| `-u` | 显示分区大小时使用扇区而非柱面 |

## 🔧 交互式命令

| 命令 | 说明 |
|------|------|
| `m` | 显示帮助菜单 |
| `p` | 显示当前分区表 |
| `n` | 创建新分区 |
| `d` | 删除分区 |
| `t` | 更改分区类型 |
| `a` | 设置活动分区（仅MBR） |
| `w` | 写入分区表并退出 |
| `q` | 退出而不保存 |

## 💡 使用示例

### 1. 查看磁盘分区信息
```bash
# 查看所有磁盘分区
sudo fdisk -l

# 查看特定磁盘
sudo fdisk -l /dev/sda

# 查看分区大小
sudo fdisk -s /dev/sda1
```

### 2. 创建新分区
```bash
# 进入fdisk交互模式
sudo fdisk /dev/sda

# 在交互模式中：
# p 显示当前分区
# n 创建新分区
#   - 选择分区类型（主分区p，扩展分区e）
#   - 选择分区号
#   - 设置起始扇区（默认）
#   - 设置分区大小（+1G, +100M等）
# w 写入并退出
```

### 3. 删除分区
```bash
sudo fdisk /dev/sda
# d 删除分区
# 选择要删除的分区号
# w 写入更改
```

### 4. 更改分区类型
```bash
sudo fdisk /dev/sda
# t 更改分区类型
# 选择分区号
# 输入分区类型代码（82=Linux swap, 83=Linux, 8e=LVM等）
# w 写入更改
```

### 5. 分区大小计算
```bash
#!/bin/bash
# 分区大小计算脚本

DEVICE="/dev/sda"
TOTAL_SIZE=$(sudo fdisk -s "$DEVICE")
echo "磁盘总大小: $TOTAL_SIZE 扇区"

# 计算1GB分区需要的扇区数（假设扇区大小512字节）
SECTORS_PER_GB=$((1024*1024*1024/512))
echo "1GB = $SECTORS_PER_GB 扇区"

# 显示分区信息
sudo fdisk -l "$DEVICE" | grep "^$DEVICE"
```

### 6. 安全的分区操作
```bash
#!/bin/bash
# 安全分区操作脚本

DEVICE="/dev/sda"
BACKUP_FILE="/root/partition_table_$(date +%Y%m%d).bak"

echo "创建分区表备份..."
sudo sfdisk -d "$DEVICE" > "$BACKUP_FILE"
echo "备份已保存到: $BACKUP_FILE"

echo "当前分区表:"
sudo fdisk -l "$DEVICE"

read -p "是否继续分区操作？(y/N): " confirm
if [ "$confirm" != "y" ] && [ "$confirm" != "Y" ]; then
    echo "操作已取消"
    exit 0
fi

# 执行分区操作
sudo fdisk "$DEVICE"
```

## 🏆 最佳实践

### 1. 分区规划
```bash
# 服务器分区规划示例
# /boot: 1GB (EFI分区)
# /: 50GB (根分区)
# /home: 剩余空间 (用户数据)
# swap: RAM大小的1-2倍

# 查看磁盘大小
lsblk -b /dev/sda
# 或者
sudo fdisk -l /dev/sda | grep "Disk /"
```

### 2. GPT分区支持
```bash
# 检查磁盘是否支持GPT
sudo fdisk -l /dev/sda | grep -i gpt

# 创建GPT分区（需要gdisk或parted）
sudo gdisk /dev/sda
# 或者使用parted
sudo parted /dev/sda mklabel gpt
```

### 3. 分区备份和恢复
```bash
# 备份分区表
sudo sfdisk -d /dev/sda > partition_backup.txt

# 恢复分区表
sudo sfdisk /dev/sda < partition_backup.txt

# 或者使用dd备份MBR
sudo dd if=/dev/sda of=mbr_backup.img bs=512 count=1
```

### 4. 分区类型设置
```bash
# 常用分区类型代码
# 82: Linux swap
# 83: Linux filesystem
# 8e: Linux LVM
# ef: EFI System
# 7: NTFS (Windows)

# 设置交换分区
sudo fdisk /dev/sda
# t 选择分区
# 82 设置为Linux swap
```

### 5. 磁盘性能优化
```bash
# 对齐分区到4K边界（SSD优化）
sudo fdisk /dev/sda
# 创建分区时，确保起始扇区是8的倍数（4K/512=8）

# 查看分区对齐
sudo fdisk -l /dev/sda | grep "start"
```

## ⚠️ 注意事项

1. **危险操作**：分区操作可能导致数据丢失
2. **备份重要**：操作前务必备份数据
3. **设备确认**：确保操作正确的磁盘设备
4. **分区表类型**：fdisk主要用于MBR，GPT使用gdisk
5. **文件系统**：创建分区后需要格式化文件系统

## 🔗 相关命令

- `parted` - GNU分区工具（更现代）
- `gdisk` - GPT磁盘分区工具
- `mkfs` - 创建文件系统
- `mount` - 挂载文件系统
- `lsblk` - 列出块设备

## 📚 学习路径

1. 理解分区概念：主分区、扩展分区、逻辑分区
2. 掌握基本操作：查看分区、创建分区、删除分区
3. 学习分区类型：Linux、swap、EFI等
4. 理解MBR vs GPT：不同分区表类型的区别
5. 掌握安全操作：备份、验证、恢复

## 🎯 实际应用场景

- **系统安装**：为新系统创建分区
- **磁盘扩容**：重新规划磁盘分区
- **多系统**：为多操作系统创建分区
- **存储管理**：管理存储设备的分区结构

## 🎯 如果只记这一条命令

**最核心用法**: `fdisk -l`
- **用途**: 列出所有磁盘分区信息
- **为什么**: 这是最基础的磁盘管理命令，快速了解系统磁盘结构
- **示例**: 
  ```bash
  fdisk -l
  # 显示所有磁盘的分区表信息，包括分区大小、类型等
  ```
