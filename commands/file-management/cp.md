# cp - 复制文件和目录

`cp` (Copy) 命令用于复制文件和目录，是文件管理中最常用的命令之一。

## 📖 语法

```bash
cp [选项] 源文件 目标文件
cp [选项] 源文件... 目标目录
```

## 🔧 常用选项

| 选项 | 说明 |
|------|------|
| `-i` | 复制前询问是否覆盖 |
| `-r` | 递归复制目录 |
| `-v` | 显示复制过程的详细信息 |
| `-p` | 保留文件属性（权限、所有者、时间戳） |
| `-a` | 归档模式，相当于 `-dpR` |
| `-u` | 只在源文件比目标文件新时才复制 |
| `-n` | 不覆盖已存在的文件 |
| `-l` | 创建硬链接而不是复制 |
| `-s` | 创建符号链接而不是复制 |
| `-b` | 创建备份 |

## 💡 使用示例

### 1. 复制单个文件
```bash
cp file.txt file_backup.txt
```

### 2. 复制到目录
```bash
cp file.txt /home/user/Documents/
```

### 3. 复制多个文件到目录
```bash
cp file1.txt file2.txt file3.txt /home/user/Documents/
```

### 4. 递归复制目录
```bash
cp -r source_dir target_dir
```

### 5. 保留文件属性
```bash
cp -p important_file.txt backup/
```

### 6. 归档复制（保留所有属性）
```bash
cp -a source_dir backup/
```

### 7. 交互式复制（询问覆盖）
```bash
cp -i file.txt existing_file.txt
# 输出示例：
# cp: overwrite 'existing_file.txt'? y
```

### 8. 只复制更新的文件
```bash
cp -u *.txt backup/
```

### 9. 显示复制过程
```bash
cp -v *.txt backup/
# 输出示例：
# 'file1.txt' -> 'backup/file1.txt'
# 'file2.txt' -> 'backup/file2.txt'
```

### 10. 创建备份
```bash
cp -b config.txt config.txt.backup
```

## 🏆 最佳实践

### 1. 安全复制（总是询问）
```bash
# 在 ~/.bashrc 中设置别名
alias cp='cp -i'
alias mv='mv -i'
alias rm='rm -i'
```

### 2. 备份重要文件
```bash
# 创建带时间戳的备份
cp config.php config.php.$(date +%Y%m%d_%H%M%S)

# 或者使用简化的时间戳
cp config.php config.php.bak
```

### 3. 复制目录结构
```bash
# 复制整个项目结构
cp -a /home/user/project /home/user/project_backup

# 只复制目录结构（不复制文件）
find source_dir -type d -exec mkdir -p target_dir/{} \;
```

### 4. 同步文件
```bash
# 只复制更新的文件
cp -ru source_dir/* target_dir/

# 或者使用 rsync（推荐）
rsync -av source_dir/ target_dir/
```

### 5. 批量复制特定类型的文件
```bash
# 复制所有 .txt 文件
cp *.txt backup/

# 复制所有图片文件
cp *.jpg *.png *.gif images_backup/

# 使用 find 复制特定文件
find . -name "*.log" -exec cp {} logs_backup/ \;
```

### 6. 处理大文件复制
```bash
# 显示进度（需要安装 pv）
cp large_file.iso | pv > target.iso

# 或者使用 rsync 显示进度
rsync --progress large_file.iso target.iso
```

### 7. 创建符号链接或硬链接
```bash
# 创建符号链接
cp -s original_file link_file

# 创建硬链接
cp -l original_file link_file
```

### 8. 复制时排除某些文件
```bash
# 使用 tar 排除文件后复制
tar -cf - source_dir --exclude="*.tmp" | tar -xf - -C target_dir

# 或者使用 rsync 排除
rsync -av --exclude="*.tmp" source_dir/ target_dir/
```

## ⚠️ 注意事项

1. **覆盖文件**：默认会覆盖同名文件，使用 `-i` 避免意外覆盖
2. **权限问题**：复制时可能需要适当的读写权限
3. **磁盘空间**：复制大文件时确保目标位置有足够空间
4. **特殊文件**：设备文件、套接字等特殊文件复制时要小心
5. **硬链接限制**：不能跨文件系统创建硬链接

## 🔗 相关命令

- `mv` - 移动/重命名文件
- `rsync` - 高级文件同步工具
- `scp` - 安全复制（远程）
- `tar` - 归档和压缩
- `dd` - 低级复制工具

## 📚 学习路径

1. 掌握基本用法：`cp source target`
2. 学习目录复制：`cp -r`
3. 理解文件属性保留：`cp -p`, `cp -a`
4. 掌握安全选项：`cp -i`, `cp -n`
5. 学习高级用法：链接、备份、同步

## 🎯 实际应用场景

- **备份文件**：创建重要文件的备份副本
- **部署代码**：复制文件到服务器
- **数据迁移**：在存储设备间复制数据
- **版本控制**：创建文件的历史版本

## 🎯 如果只记这一条命令

**最核心用法**: `cp -r source_dir target_dir`
- **用途**: 递归复制整个目录及其内容
- **为什么**: 这是最常用的复制命令，可以复制文件和目录
- **示例**: 
  ```bash
  cp -r /home/user/documents /backup/
  # 将整个documents目录复制到backup目录下
  ```
