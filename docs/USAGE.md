# 使用指南

本项目是一个完整的 Linux 命令学习工程，帮助您系统性地学习和掌握 Linux 命令行工具。

## 🚀 快速开始

### 1. 克隆项目
```bash
git clone <repository-url>
cd learn-linux-command
```

### 2. 查看项目结构
```bash
tree .  # 如果安装了 tree 命令
# 或者
find . -type f | head -20
```

### 3. 开始学习
```bash
# 查看所有可用命令
python scripts/search_commands.py categories

# 搜索特定命令
python scripts/search_commands.py search "文件"

# 查看命令详情
python scripts/search_commands.py show ls
```

## 📖 学习方法

### 阶段一：基础命令（推荐新手从这里开始）
1. **文件管理基础**
   - `ls` - 列出目录内容
   - `cd` - 切换目录
   - `pwd` - 显示当前目录
   - `mkdir` - 创建目录

2. **文件操作**
   - `cp` - 复制文件
   - `mv` - 移动/重命名
   - `rm` - 删除文件
   - `touch` - 创建文件

3. **文件查找**
   - `find` - 高级查找
   - `locate` - 快速查找

### 阶段二：文本处理
1. **基本查看**
   - `cat` - 查看文件内容
   - `more`/`less` - 分页查看

2. **搜索和过滤**
   - `grep` - 文本搜索
   - `sed` - 流编辑
   - `awk` - 文本处理

### 阶段三：系统管理
1. **进程管理**
   - `ps` - 查看进程
   - `top`/`htop` - 进程监控
   - `kill` - 终止进程

2. **权限管理**
   - `chmod` - 修改权限
   - `chown` - 修改所有者
   - `sudo` - 超级用户权限

### 阶段四：网络工具
1. **网络诊断**
   - `ping` - 测试连接
   - `ifconfig`/`ip` - 网络配置
   - `netstat`/`ss` - 网络状态

2. **数据传输**
   - `curl`/`wget` - 下载工具
   - `scp` - 安全复制
   - `rsync` - 高级同步

## 🛠️ 工具使用

### 命令搜索工具

#### 交互模式
```bash
python scripts/search_commands.py
```

#### 命令行模式
```bash
# 搜索命令
python scripts/search_commands.py search "文件管理"

# 查看命令详情
python scripts/search_commands.py show ls

# 显示所有分类
python scripts/search_commands.py categories
```

### 学习建议

#### 1. 理论结合实践
- 先阅读命令文档了解用法
- 在终端中实际练习命令
- 理解每个选项的作用

#### 2. 建立命令体系
- 按照功能分类记忆命令
- 理解命令间的关系和组合使用
- 创建自己的命令别名

#### 3. 安全意识
- 了解危险命令（如 `rm -rf /`）
- 养成备份的习惯
- 使用 `--dry-run` 或 `-i` 选项

#### 4. 高效技巧
```bash
# 创建有用的别名
echo "alias ll='ls -lh'" >> ~/.bashrc
echo "alias ..='cd ..'" >> ~/.bashrc

# 使用 Tab 补全
# 输入命令前缀后按 Tab 键

# 查看命令历史
history | grep "ls"
```

## 📚 文档结构

### 命令文档格式
每个命令文档包含以下部分：
- **语法** - 命令的基本语法
- **常用选项** - 重要选项说明
- **使用示例** - 详细的实际例子
- **最佳实践** - 推荐的使用方法
- **注意事项** - 需要注意的问题
- **相关命令** - 类似或相关的命令

### 示例解读
```bash
# 基本用法示例
ls

# 带选项的完整示例
ls -la /home/user

# 组合使用示例
ls -la | grep "\.txt$" | wc -l
```

## 🎯 学习目标

### 初级目标
- 掌握 20 个基础命令
- 理解文件系统结构
- 能进行基本的文件操作
- 知道如何获取帮助

### 中级目标
- 掌握 50 个常用命令
- 能编写简单的 shell 脚本
- 理解权限和用户管理
- 能进行系统监控和故障排查

### 高级目标
- 掌握 100+ 个命令
- 能进行复杂的文本处理
- 熟练使用正则表达式
- 能进行系统管理和网络配置

## 🔧 常用技巧

### 1. 获取帮助
```bash
# 查看命令帮助
man ls
ls --help

# 查看命令位置
which ls
type ls

# 搜索手册页
apropos "list directory"
```

### 2. 命令组合
```bash
# 管道使用
ls -la | grep "\.log$" | sort

# 命令替换
mkdir "backup_$(date +%Y%m%d)"

# 条件执行
ls file.txt && echo "文件存在" || echo "文件不存在"
```

### 3. 历史和重复执行
```bash
# 查看历史
history

# 重复执行上一条命令
!!

# 搜索历史
Ctrl + R

# 执行历史中的命令
!123  # 执行第 123 条命令
```

### 4. 文件名通配符
```bash
# 匹配任意字符
ls *.txt

# 匹配单个字符
ls file?.txt

# 字符集合
ls file[123].txt

# 排除匹配
ls !(*.bak)
```

## 🚨 安全注意事项

### 危险命令
```bash
# 这些命令可能造成严重后果
rm -rf /
dd if=/dev/zero of=/dev/sda
chmod -R 777 /
```

### 安全习惯
```bash
# 使用交互式删除
alias rm='rm -i'

# 重要操作前确认
ls -la important_dir/
rm -rf important_dir/

# 使用版本控制
git add .
git commit -m "备份重要文件"
```

## 📈 进阶学习

### 推荐资源
- **在线教程**: Linux Journey, Linux Command Line
- **书籍**: "The Linux Command Line", "Linux Pocket Guide"
- **练习平台**: OverTheWire, HackTheBox

### 实践建议
1. 在虚拟机中练习命令
2. 参与开源项目
3. 编写自动化脚本
4. 学习系统管理

## ❓ 常见问题

### Q: 如何记住这么多命令？
A: 不要死记硬背，按照功能分类，结合实际使用场景记忆。

### Q: 应该使用哪个 shell？
A: Bash 是最常用的，Zsh 功能更强大，Fish 更用户友好。

### Q: 如何处理命令错误？
A: 查看错误信息，使用 `man` 命令查阅文档，搜索解决方案。

### Q: 学习曲线太陡峭怎么办？
A: 从基础命令开始，逐步深入，每天学习 2-3 个新命令。

## 🤝 贡献

欢迎提交 Issue 和 Pull Request 来改进这个项目！

- 报告文档错误
- 补充新的使用示例
- 添加更多命令文档
- 改进搜索工具
