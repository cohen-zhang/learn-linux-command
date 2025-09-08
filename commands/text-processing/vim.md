# vim 编辑器命令详解

vim 是一个功能强大的文本编辑器，是 vi 编辑器的增强版本。它支持多种编辑模式，具有强大的文本编辑和搜索替换功能。

## 📖 基本概念

vim 有三种主要模式：
- **普通模式 (Normal Mode)** - 默认模式，用于导航和执行命令
- **插入模式 (Insert Mode)** - 用于输入和编辑文本
- **命令模式 (Command Mode)** - 用于执行保存、退出等操作

## 🚀 基本操作

### 启动 vim

```bash
# 创建新文件
vim filename.txt

# 打开现有文件
vim existing_file.txt

# 以只读模式打开文件
vim -R filename.txt

# 打开文件并跳转到指定行
vim +10 filename.txt
```

### 模式切换

```bash
# 从普通模式进入插入模式
i           # 在光标前插入
a           # 在光标后插入
o           # 在下一行插入
O           # 在上一行插入
I           # 在行首插入
A           # 在行尾插入

# 从插入模式返回普通模式
Esc         # 按 ESC 键

# 进入命令模式
:           # 在普通模式下按冒号
```

## 🎯 常用命令

### 文件操作

```bash
# 保存文件
:w          # 保存当前文件
:w filename # 另存为新文件
:wq         # 保存并退出
:x          # 保存并退出（如果文件有修改）

# 退出 vim
:q          # 退出（如果文件未修改）
:q!         # 强制退出，不保存修改
ZZ          # 保存并退出（大写 ZZ）
ZQ          # 不保存退出（大写 ZQ）
```

### 光标移动

```bash
# 基本移动
h           # 左移
j           # 下移
k           # 上移
l           # 右移

# 单词移动
w           # 移动到下一个单词开头
b           # 移动到上一个单词开头
e           # 移动到当前单词结尾

# 行移动
0           # 移动到行首
^           # 移动到行首第一个非空字符
$           # 移动到行尾
gg          # 移动到文件开头
G           # 移动到文件末尾
:n          # 移动到第 n 行（n 为数字）

# 页面移动
Ctrl+f      # 向下翻页
Ctrl+b      # 向上翻页
Ctrl+d      # 向下翻半页
Ctrl+u      # 向上翻半页
```

### 文本编辑

```bash
# 删除操作
x           # 删除光标下的字符
X           # 删除光标前的字符
dd          # 删除当前行
dw          # 删除一个单词
d$          # 删除从光标到行尾
d0          # 删除从光标到行首

# 复制操作
yy          # 复制当前行
yw          # 复制一个单词
y$          # 复制从光标到行尾

# 粘贴操作
p           # 在光标后粘贴
P           # 在光标前粘贴

# 撤销和重做
u           # 撤销上一步操作
Ctrl+r      # 重做上一步操作
```

### 搜索和替换

```bash
# 搜索
/pattern    # 向下搜索 pattern
?pattern    # 向上搜索 pattern
n           # 查找下一个
N           # 查找上一个

# 替换
:s/old/new/         # 替换当前行第一个 old 为 new
:s/old/new/g        # 替换当前行所有 old 为 new
:%s/old/new/g       # 替换整个文件中所有 old 为 new
:%s/old/new/gc      # 替换整个文件，每次替换前确认
```

## 💡 高级功能

### 多行操作

```bash
# 选择多行
V           # 进入可视行模式
Ctrl+v      # 进入可视块模式

# 缩进
>>          # 向右缩进
<<          # 向左缩进
>G          # 从当前行到文件末尾向右缩进
```

### 窗口操作

```bash
# 分割窗口
:sp filename    # 水平分割窗口
:vsp filename   # 垂直分割窗口

# 窗口切换
Ctrl+w h        # 切换到左窗口
Ctrl+w j        # 切换到下窗口
Ctrl+w k        # 切换到上窗口
Ctrl+w l        # 切换到右窗口

# 关闭窗口
:q              # 关闭当前窗口
:qa             # 关闭所有窗口
```

### 宏录制

```bash
# 开始录制宏
q[letter]       # 开始录制宏到指定字母

# 停止录制
q               # 停止录制

# 执行宏
@[letter]       # 执行指定字母的宏
@@              # 重复执行上一个宏
```

## 🔧 配置和插件

### 基本配置

```bash
# 在 ~/.vimrc 中添加配置
set number          # 显示行号
set syntax on       # 启用语法高亮
set autoindent      # 自动缩进
set expandtab       # 使用空格代替制表符
set tabstop=4       # 制表符宽度
set shiftwidth=4    # 缩进宽度
```

### 常用插件

```bash
# 使用 vim-plug 安装插件
# 在 ~/.vimrc 中添加：
call plug#begin('~/.vim/plugged')
Plug 'preservim/nerdtree'      # 文件树
Plug 'vim-airline/vim-airline' # 状态栏
Plug 'junegunn/fzf'            # 模糊查找
call plug#end()

# 安装插件
:PlugInstall
```

## 📝 实际应用示例

### 示例 1：编辑配置文件

```bash
# 打开配置文件
vim /etc/nginx/nginx.conf

# 搜索配置项
/worker_processes

# 修改配置
i           # 进入插入模式
4           # 输入新值
Esc         # 返回普通模式

# 保存并退出
:wq
```

### 示例 2：批量替换

```bash
# 打开文件
vim log.txt

# 替换所有 "ERROR" 为 "WARNING"
:%s/ERROR/WARNING/g

# 替换前确认
:%s/ERROR/WARNING/gc
```

### 示例 3：多行编辑

```bash
# 选择多行
V           # 进入可视行模式
5j          # 向下选择 5 行

# 批量缩进
>           # 向右缩进选中的行
```

## 🎓 最佳实践

1. **经常保存** - 使用 `:w` 定期保存文件
2. **使用撤销** - 操作错误时使用 `u` 撤销
3. **学习快捷键** - 掌握常用快捷键提高效率
4. **使用搜索** - 善用搜索功能快速定位
5. **配置环境** - 根据需求配置 `.vimrc` 文件

## 🚨 注意事项

- 在插入模式下，大部分按键会直接输入文本
- 使用 `:q!` 强制退出会丢失所有未保存的修改
- 宏录制时要小心，错误的操作会被重复执行
- 在大型文件中使用全局替换前先备份

## 📚 相关命令

- `vi` - 经典的文本编辑器
- `nano` - 简单易用的文本编辑器
- `emacs` - 功能强大的编辑器
- `gedit` - GNOME 桌面环境的文本编辑器

## 🔗 更多资源

- [vim 官方文档](https://www.vim.org/docs.php)
- [vim 教程](https://vim.rtorr.com/)
- [vim 快捷键速查表](https://vim.cheatography.com/)


