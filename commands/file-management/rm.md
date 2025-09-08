# rm - 删除文件和目录

`rm` (Remove) 命令用于删除文件和目录，是最危险的命令之一，需要谨慎使用。

## 📖 语法

```bash
rm [选项] 文件/目录...
```

## 🔧 常用选项

| 选项 | 说明 |
|------|------|
| `-i` | 删除前询问确认 |
| `-f` | 强制删除，不询问 |
| `-r` | 递归删除目录及其内容 |
| `-v` | 显示删除过程的详细信息 |
| `-d` | 删除空目录 |
| `--one-file-system` | 不跨越文件系统边界 |

## 💡 使用示例

### 1. 删除单个文件
```bash
rm file.txt
```

### 2. 删除多个文件
```bash
rm file1.txt file2.txt file3.txt
```

### 3. 删除目录及其内容
```bash
rm -r directory/
```

### 4. 交互式删除（询问确认）
```bash
rm -i important.txt
# 输出示例：
# rm: remove regular file 'important.txt'? y
```

### 5. 显示删除过程
```bash
rm -v *.tmp
# 输出示例：
# removed 'temp1.tmp'
# removed 'temp2.tmp'
```

### 6. 强制删除（不询问）
```bash
rm -f unwanted_file.txt
```

### 7. 删除特定类型的文件
```bash
# 删除所有 .tmp 文件
rm *.tmp

# 删除所有备份文件
rm *~
```

### 8. 安全删除重要目录
```bash
# 先列出要删除的内容
ls -la important_dir/

# 确认后删除
rm -rf important_dir/
```

### 9. 删除隐藏文件
```bash
rm -f .*
```

### 10. 删除空目录
```bash
rm -d empty_directory/
```

## 🏆 最佳实践

### 1. 安全设置（强烈推荐）
```bash
# 在 ~/.bashrc 中设置别名
alias rm='rm -i'
alias cp='cp -i'
alias mv='mv -i'
```

### 2. 使用回收站代替直接删除
```bash
# 创建回收站函数
trash() {
    mkdir -p ~/.trash
    mv "$@" ~/.trash/
}

# 清空回收站（谨慎使用）
empty_trash() {
    rm -rf ~/.trash/*
}
```

### 3. 删除前确认内容
```bash
# 删除大目录前先查看大小
du -sh large_directory/
ls -la large_directory/

# 然后删除
rm -rf large_directory/
```

### 4. 安全删除模式
```bash
# 创建安全删除函数
safe_rm() {
    echo "要删除的文件："
    ls -la "$@"
    echo -n "确认删除？(y/N): "
    read answer
    if [ "$answer" = "y" ] || [ "$answer" = "Y" ]; then
        rm -rf "$@"
        echo "已删除"
    else
        echo "取消删除"
    fi
}
```

### 5. 定期清理临时文件
```bash
# 清理临时文件
rm -f /tmp/*.tmp
rm -f ~/.cache/thumbnails/*
find ~/Downloads -name "*.torrent" -mtime +30 -delete
```

### 6. 删除特定时间前的文件
```bash
# 删除7天前的日志文件
find /var/log -name "*.log" -mtime +7 -delete

# 删除30天前的下载文件
find ~/Downloads -mtime +30 -delete
```

### 7. 交互式删除大目录
```bash
# 删除前询问
rm -ri large_directory/
```

### 8. 使用 find 安全删除
```bash
# 只删除特定类型的文件
find . -name "*.bak" -type f -delete

# 删除空目录
find . -type d -empty -delete
```

## ⚠️ 注意事项

1. **危险命令**：`rm -rf /` 会删除整个系统！
2. **无回收站**：删除的文件无法恢复
3. **权限问题**：需要适当的写权限才能删除
4. **递归删除**：`-r` 会删除目录及其所有内容
5. **通配符风险**：`rm *` 在错误目录执行很危险

## 🔗 相关命令

- `rmdir` - 只删除空目录
- `trash-cli` - 命令行回收站工具
- `find` - 查找并删除特定文件
- `shred` - 安全删除文件（覆盖数据）
- `wipe` - 安全擦除文件

## 📚 学习路径

1. 掌握基本用法：`rm file.txt`
2. 理解危险性并设置安全别名
3. 学习递归删除：`rm -r`
4. 掌握安全删除实践
5. 学习批量删除技巧

## 🎯 实际应用场景

- **清理磁盘空间**：删除临时文件和缓存
- **系统维护**：清理日志文件和备份
- **项目清理**：删除构建产物和临时文件
- **安全删除**：永久删除敏感文件

## 🎯 如果只记这一条命令

**最核心用法**: `rm -rf target`
- **用途**: 强制递归删除目录及其所有内容
- **为什么**: 这是最彻底的删除命令，但请谨慎使用
- **示例**: 
  ```bash
  rm -rf /tmp/old_files/
  # 删除临时目录及其所有内容（请确认路径正确）
  ```
