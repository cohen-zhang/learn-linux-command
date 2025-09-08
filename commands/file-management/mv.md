# mv - 移动/重命名文件和目录

`mv` (Move) 命令用于移动文件和目录，也可以用来重命名文件。

## 📖 语法

```bash
mv [选项] 源文件 目标文件
mv [选项] 源文件... 目标目录
```

## 🔧 常用选项

| 选项 | 说明 |
|------|------|
| `-i` | 移动前询问是否覆盖 |
| `-v` | 显示移动过程的详细信息 |
| `-u` | 只在源文件比目标文件新时才移动 |
| `-n` | 不覆盖已存在的文件 |
| `-b` | 创建备份 |
| `-f` | 强制移动，不询问 |

## 💡 使用示例

### 1. 重命名文件
```bash
mv old_name.txt new_name.txt
```

### 2. 移动文件到目录
```bash
mv file.txt /home/user/Documents/
```

### 3. 移动多个文件到目录
```bash
mv file1.txt file2.txt file3.txt /home/user/Documents/
```

### 4. 移动目录
```bash
mv source_dir target_location/
```

### 5. 批量重命名
```bash
# 重命名所有 .txt 文件为 .bak
for file in *.txt; do
    mv "$file" "${file%.txt}.bak"
done
```

### 6. 交互式移动（询问覆盖）
```bash
mv -i important.txt existing.txt
# 输出示例：
# mv: overwrite 'existing.txt'? y
```

### 7. 显示移动过程
```bash
mv -v *.txt backup/
# 输出示例：
# 'file1.txt' -> 'backup/file1.txt'
# 'file2.txt' -> 'backup/file2.txt'
```

### 8. 只移动更新的文件
```bash
mv -u *.log archive/
```

### 9. 移动并创建备份
```bash
mv -b config.php config.php.backup
```

### 10. 强制移动（不询问）
```bash
mv -f temp_file.txt /tmp/
```

## 🏆 最佳实践

### 1. 安全移动设置
```bash
# 在 ~/.bashrc 中设置别名
alias mv='mv -i'
alias cp='cp -i'
alias rm='rm -i'
```

### 2. 批量重命名技巧
```bash
# 添加前缀
for file in *.jpg; do
    mv "$file" "vacation_$file"
done

# 移除前缀
for file in prefix_*; do
    mv "$file" "${file#prefix_}"
done

# 改变扩展名
for file in *.JPG; do
    mv "$file" "${file%.JPG}.jpg"
done
```

### 3. 组织文件结构
```bash
# 将所有图片移动到 images 目录
mv *.jpg *.png *.gif images/

# 按类型组织文件
mkdir -p {documents,images,videos,music}
mv *.txt *.doc documents/
mv *.mp4 *.avi videos/
mv *.mp3 music/
```

### 4. 日志轮转
```bash
# 轮转日志文件
mv app.log app.log.1
mv app.log.1 app.log.2
# ... 或者更优雅的方式
ls -t app.log.* | head -n 5 | xargs -I {} mv {} {}.old
```

### 5. 临时文件清理
```bash
# 移动临时文件到垃圾箱
mkdir -p ~/.trash
mv *.tmp ~/.trash/

# 清空垃圾箱（谨慎使用）
rm -rf ~/.trash/*
```

### 6. 重构目录结构
```bash
# 将文件移动到子目录
mkdir archive
mv *.old archive/

# 重新组织项目结构
mkdir -p src/{main,test}
mv *.java src/main/
mv *Test.java src/test/
```

### 7. 处理带空格的文件名
```bash
# 使用引号处理空格
mv "old file.txt" "new file.txt"

# 使用转义
mv old\ file.txt new\ file.txt
```

## ⚠️ 注意事项

1. **覆盖风险**：移动操作会覆盖同名文件，使用 `-i` 保护重要文件
2. **文件系统限制**：不能跨文件系统移动大目录（会复制而不是移动）
3. **权限问题**：需要源位置的读权限和目标位置的写权限
4. **目录移动**：移动目录时，其内容也会被移动
5. **硬链接**：移动硬链接文件时会断开其他链接

## 🔗 相关命令

- `cp` - 复制文件和目录
- `rm` - 删除文件和目录
- `rename` - 批量重命名工具
- `find` - 查找文件
- `mkdir` - 创建目录

## 📚 学习路径

1. 掌握基本用法：`mv source target`
2. 理解重命名和移动的区别
3. 学习安全选项：`mv -i`, `mv -n`
4. 掌握批量重命名技巧
5. 学习文件组织最佳实践

## 🎯 实际应用场景

- **文件整理**：重新组织文件和目录结构
- **备份管理**：移动旧文件到归档目录
- **重构项目**：重新组织代码文件结构
- **日志轮转**：管理日志文件的生命周期

## 🎯 如果只记这一条命令

**最核心用法**: `mv old_name new_name`
- **用途**: 重命名文件或目录，或移动文件到新位置
- **为什么**: 这是最常用的移动/重命名命令，一个命令完成两个功能
- **示例**: 
  ```bash
  mv oldfile.txt newfile.txt
  # 将oldfile.txt重命名为newfile.txt
  ```
