# Linux 命令学习指南

一个完整的 Linux 命令学习工程，包含详细的命令说明、使用示例和最佳实践。

## 🎯 项目特色

- 📚 **系统化学习** - 按功能分类组织命令
- 💡 **实战示例** - 每个命令都有详细的使用示例
- 🏆 **最佳实践** - 包含实际应用中的最佳实践
- 🔍 **快速搜索** - 支持命令快速查找
- 📖 **详细文档** - 每个命令都有完整的说明文档

## 📁 项目结构

```
learn-linux-command/
├── README.md                 # 项目说明
├── commands/                 # 命令文档目录
│   ├── file-management/     # 文件管理命令
│   ├── text-processing/     # 文本处理命令
│   ├── system-admin/        # 系统管理命令
│   ├── network/             # 网络工具命令
│   ├── process/             # 进程管理命令
│   ├── permission/          # 权限管理命令
│   ├── package/             # 包管理命令
│   ├── compression/         # 压缩归档命令
│   ├── search/              # 搜索查找命令
│   ├── disk/                # 磁盘管理命令
│   └── utils/               # 其他实用工具
├── scripts/                 # 工具脚本
├── data/                    # 命令索引数据
└── docs/                    # 项目文档
```

## 🗂️ 命令分类

### 文件管理 (file-management/)
- `ls` - 列出目录内容
- `cd` - 切换目录
- `pwd` - 显示当前工作目录
- `mkdir` - 创建目录
- `rmdir` - 删除空目录
- `rm` - 删除文件或目录
- `cp` - 复制文件和目录
- `mv` - 移动/重命名文件
- `touch` - 创建空文件或更新时间戳
- `find` - 查找文件
- `locate` - 快速查找文件

### 文本处理 (text-processing/)
- `cat` - 连接文件并打印到标准输出
- `more` - 分页显示文件内容
- `less` - 分页显示文件内容（增强版）
- `head` - 显示文件开头内容
- `tail` - 显示文件结尾内容
- `grep` - 文本搜索工具
- `sed` - 流编辑器
- `awk` - 文本处理工具
- `vim` - 功能强大的文本编辑器
- `sort` - 排序工具
- `uniq` - 去除重复行
- `wc` - 统计行数、单词数、字符数

**vim 示例文件** - 包含模式切换、光标移动、文本编辑、搜索替换等练习文件

### 系统管理 (system-admin/)
- `ps` - 显示进程状态
- `top` - 实时显示系统进程
- `htop` - 增强版的 top 命令
- `free` - 显示内存使用情况
- `df` - 显示磁盘空间使用情况
- `du` - 显示目录或文件的磁盘使用情况
- `uname` - 显示系统信息
- `who` - 显示当前登录用户
- `w` - 显示登录用户和他们在做什么
- `uptime` - 显示系统运行时间
- `shutdown` - 关闭系统

### 网络工具 (network/)
- `ping` - 测试网络连接
- `ifconfig` - 配置网络接口
- `ip` - 显示/操作路由、设备、网络
- `netstat` - 显示网络状态
- `ss` - 显示套接字统计信息
- `curl` - 传输数据的工具
- `wget` - 从网络下载文件
- `ssh` - OpenSSH SSH 客户端
- `scp` - 安全复制
- `rsync` - 远程同步工具

### 进程管理 (process/)
- `ps` - 显示进程状态
- `kill` - 发送信号到进程
- `killall` - 按名称杀死进程
- `pkill` - 按名称或属性杀死进程
- `pgrep` - 查找进程
- `nice` - 运行程序并设置优先级
- `renice` - 更改运行进程的优先级
- `jobs` - 显示作业状态
- `bg` - 将作业放到后台运行
- `fg` - 将作业放到前台运行

### 权限管理 (permission/)
- `chmod` - 更改文件权限
- `chown` - 更改文件所有者
- `chgrp` - 更改文件所属组
- `umask` - 设置文件创建时的默认权限
- `su` - 切换用户
- `sudo` - 以其他用户身份执行命令
- `passwd` - 更改用户密码
- `useradd` - 创建新用户
- `usermod` - 修改用户信息
- `userdel` - 删除用户

### 包管理 (package/)
- `apt` - Debian/Ubuntu 包管理
- `apt-get` - Debian/Ubuntu 包管理
- `dpkg` - Debian 包管理器
- `yum` - CentOS/RHEL 包管理
- `dnf` - Fedora 包管理
- `pacman` - Arch Linux 包管理
- `zypper` - openSUSE 包管理
- `snap` - 通用包管理
- `flatpak` - 通用包管理

### 压缩归档 (compression/)
- `tar` - 归档工具
- `gzip` - GNU 压缩工具
- `gunzip` - GNU 解压工具
- `bzip2` - bzip2 压缩工具
- `bunzip2` - bzip2 解压工具
- `xz` - xz 压缩工具
- `zip` - 压缩工具
- `unzip` - 解压工具
- `rar` - RAR 归档工具
- `unrar` - RAR 解压工具

### 搜索查找 (search/)
- `find` - 查找文件
- `locate` - 快速查找文件
- `which` - 显示命令位置
- `whereis` - 查找命令的二进制文件、源代码和手册页
- `type` - 显示命令类型
- `grep` - 文本搜索
- `fgrep` - 快速 grep
- `egrep` - 扩展 grep

### 磁盘管理 (disk/)
- `fdisk` - 磁盘分区工具
- `parted` - GNU 分区工具
- `mkfs` - 创建文件系统
- `mount` - 挂载文件系统
- `umount` - 卸载文件系统
- `fsck` - 文件系统检查和修复
- `dd` - 转换和复制文件
- `lsblk` - 列出块设备
- `blkid` - 定位/打印块设备属性

### 其他实用工具 (utils/)
- `alias` - 创建命令别名
- `history` - 显示命令历史
- `man` - 显示手册页
- `info` - 显示 info 文档
- `help` - 显示内置命令帮助
- `whatis` - 显示命令的简短描述
- `apropos` - 搜索手册页名称和描述
- `clear` - 清除终端屏幕
- `date` - 显示或设置系统日期和时间
- `cal` - 显示日历

## 🚀 快速开始

1. 克隆项目到本地
```bash
git clone <repository-url>
cd learn-linux-command
```

2. 选择要学习的命令分类
```bash
ls commands/
```

3. 查看特定命令的详细说明
```bash
cat commands/file-management/ls.md
```

## 📖 使用指南

### 如何学习
1. **按分类学习** - 从基础的文件管理命令开始
2. **实践为主** - 每个命令都包含详细的示例
3. **理解原理** - 不仅仅是记住命令，还要理解其工作原理
4. **融会贯通** - 学习命令的组合使用

### 学习路径建议
- **初学者**：从文件管理、网络工具开始
- **系统管理员**：重点学习系统管理、进程管理、权限管理
- **开发者**：关注文本处理、搜索查找、版本控制

## 🛠️ 开发工具

- `tree` - 显示目录树结构
- `tldr` - 简化的命令帮助
- `cheat` - 命令备忘录
- `fzf` - 模糊查找器

## 📚 学习资源

- [Linux 命令行基础](https://linuxcommand.org/)
- [鸟哥的 Linux 私房菜](http://linux.vbird.org/)
- [Linux 工具快速教程](https://linuxtools-rst.readthedocs.io/)
- [The Linux Command Line](http://linuxcommand.org/tlcl.php)

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

MIT License

## 🙏 致谢

本项目参考了 [jaywcjlove/linux-command](https://github.com/jaywcjlove/linux-command) 项目的设计理念。
