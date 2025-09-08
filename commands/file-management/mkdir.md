# mkdir - 创建目录

`mkdir` (Make Directory) 命令用于创建新的目录。

## 📖 语法

```bash
mkdir [选项] 目录名...
```

## 🔧 常用选项

| 选项 | 说明 |
|------|------|
| `-p` | 创建父目录（如果不存在） |
| `-v` | 显示创建过程的详细信息 |
| `-m` | 设置目录权限 |
| `--parents` | 相当于 `-p` |
| `--verbose` | 相当于 `-v` |

## 💡 使用示例

### 1. 创建单个目录
```bash
mkdir my_directory
```

### 2. 创建多个目录
```bash
mkdir dir1 dir2 dir3
```

### 3. 创建嵌套目录结构
```bash
mkdir -p parent/child/grandchild
```

### 4. 显示创建过程
```bash
mkdir -v new_folder
# 输出示例：
# mkdir: created directory 'new_folder'
```

### 5. 设置目录权限
```bash
mkdir -m 755 my_dir
# 或者
mkdir -m u=rwx,g=rx,o=rx my_dir
```

### 6. 创建项目目录结构
```bash
mkdir -p project/{src,docs,tests,scripts}
```

### 7. 批量创建编号目录
```bash
mkdir folder_{01..10}
# 创建 folder_01, folder_02, ..., folder_10
```

### 8. 创建带日期的目录
```bash
mkdir "backup_$(date +%Y%m%d)"
# 创建类似 backup_20231215 的目录
```

### 9. 在脚本中创建临时目录
```bash
#!/bin/bash
# 创建临时目录
temp_dir=$(mktemp -d)
echo "临时目录: $temp_dir"

# 使用临时目录
cd "$temp_dir"
# ... 执行操作 ...

# 清理临时目录
cd ..
rm -rf "$temp_dir"
```

### 10. 创建目录并进入
```bash
# 组合命令
mkdir new_project && cd new_project

# 或者创建函数
mkcd() {
    mkdir -p "$1" && cd "$1"
}
mkcd my_project
```

## 🏆 最佳实践

### 1. 总是使用 `-p` 创建嵌套目录
```bash
# 推荐
mkdir -p /home/user/projects/linux/scripts

# 不推荐（如果父目录不存在会失败）
mkdir /home/user/projects/linux/scripts
```

### 2. 验证目录创建结果
```bash
# 创建目录并验证
mkdir -p new_dir && ls -ld new_dir
```

### 3. 使用有意义的目录结构
```bash
# 项目结构示例
mkdir -p project_name/{
    src/{main,test},
    docs/{api,user},
    scripts/{build,deploy,test},
    config/{dev,prod}
}
```

### 4. 设置适当的权限
```bash
# 私有目录（只有自己可访问）
mkdir -m 700 private_dir

# 共享目录（组成员可访问）
mkdir -m 755 shared_dir

# 项目目录（标准权限）
mkdir -m 755 project_dir
```

### 5. 处理特殊字符和空格
```bash
# 使用引号处理空格
mkdir "My Project Folder"

# 使用转义处理特殊字符
mkdir My\ Project\ Folder
```

### 6. 批量创建目录
```bash
# 创建月份目录
mkdir {January,February,March,April,May,June,July,August,September,October,November,December}

# 创建年份目录
mkdir 20{10..20}

# 创建网站目录结构
mkdir -p website/{css,js,images/{photos,icons},pages}
```

## ⚠️ 注意事项

1. **权限问题**：如果父目录没有写权限，会创建失败
2. **已存在目录**：如果目录已存在且没有 `-p` 选项，会报错
3. **路径长度限制**：Linux 对路径长度有限制（通常4096字符）
4. **特殊文件系统**：某些文件系统可能不支持某些字符

## 🔗 相关命令

- `rmdir` - 删除空目录
- `rm` - 删除文件和目录（强制删除）
- `touch` - 创建空文件
- `ls` - 列出目录内容
- `chmod` - 更改文件权限

## 📚 学习路径

1. 掌握基本用法：`mkdir directory_name`
2. 学习创建嵌套目录：`mkdir -p`
3. 理解权限设置：`mkdir -m`
4. 掌握批量创建技巧
5. 学习在脚本中的应用

## 🎯 实际应用场景

- **项目初始化**：创建项目目录结构
- **备份管理**：创建带日期的备份目录
- **脚本编写**：创建临时工作目录
- **系统配置**：创建系统目录结构

## 🎯 如果只记这一条命令

**最核心用法**: `mkdir -p dir1/dir2/dir3`
- **用途**: 创建多级目录结构，如果父目录不存在会自动创建
- **为什么**: 这是最实用的目录创建命令，一次创建完整的目录树
- **示例**: 
  ```bash
  mkdir -p projects/webapp/src/main/java
  # 一次性创建完整的Java项目目录结构
  ```
