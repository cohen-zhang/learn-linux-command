# alias - 创建命令别名

`alias` 命令用于创建命令别名，可以将长命令或常用命令组合简化为短命令，提高工作效率。

## 📖 语法

```bash
alias [别名]="命令"
alias [别名]  # 显示别名定义
alias         # 显示所有别名
```

## 💡 使用示例

### 1. 创建简单别名
```bash
# 常用命令别名
alias ll='ls -alF'
alias la='ls -A'
alias l='ls -CF'

# 安全命令别名
alias rm='rm -i'
alias cp='cp -i'
alias mv='mv -i'

# 目录导航别名
alias ..='cd ..'
alias ...='cd ../..'
alias ....='cd ../../..'
```

### 2. 显示别名
```bash
# 显示特定别名
alias ll

# 显示所有别名
alias
```

### 3. 复杂命令别名
```bash
# 系统监控别名
alias topcpu='ps aux --sort=-%cpu | head -10'
alias topmem='ps aux --sort=-%mem | head -10'

# 网络工具别名
alias myip='curl -s httpbin.org/ip | jq -r .origin'
alias ports='netstat -tlnp | grep LISTEN'

# Git别名
alias gs='git status'
alias ga='git add'
alias gc='git commit'
alias gp='git push'
alias gl='git log --oneline'
```

### 4. 函数式别名
```bash
# 创建目录并进入
alias mkcd='function _mkcd(){ mkdir -p "$1"; cd "$1"; }; _mkcd'

# 备份文件
alias backup='function _backup(){ cp "$1" "$1.$(date +%Y%m%d_%H%M%S).bak"; }; _backup'

# 安全删除（移动到回收站）
alias trash='mv --target-directory=$HOME/.trash/'
```

### 5. 条件别名
```bash
# 根据命令存在性创建别名
if command -v exa >/dev/null 2>&1; then
    alias ls='exa'
    alias ll='exa -alF'
    alias la='exa -a'
    alias tree='exa --tree'
else
    alias ls='ls --color=auto'
    alias ll='ls -alF --color=auto'
    alias la='ls -A --color=auto'
fi
```

## 🏆 最佳实践

### 1. 永久保存别名
```bash
# 添加到 ~/.bashrc 或 ~/.zshrc
echo "alias ll='ls -alF'" >> ~/.bashrc
echo "alias ..='cd ..'" >> ~/.bashrc

# 重新加载配置
source ~/.bashrc
```

### 2. 别名管理脚本
```bash
#!/bin/bash
# 别名管理脚本

ALIAS_FILE="$HOME/.my_aliases"

# 添加别名
add_alias() {
    local name="$1"
    local command="$2"
    echo "alias $name='$command'" >> "$ALIAS_FILE"
    echo "别名已添加: $name"
}

# 移除别名
remove_alias() {
    local name="$1"
    sed -i "/^alias $name=/d" "$ALIAS_FILE"
    echo "别名已移除: $name"
}

# 列出所有别名
list_aliases() {
    echo "自定义别名:"
    grep "^alias " "$ALIAS_FILE" | sed 's/^alias //' | sed 's/=//' | column -t -s "'"
}

# 加载别名
load_aliases() {
    if [ -f "$ALIAS_FILE" ]; then
        source "$ALIAS_FILE"
        echo "别名已加载"
    fi
}

# 使用示例
case "$1" in
    add)
        add_alias "$2" "$3"
        ;;
    remove)
        remove_alias "$2"
        ;;
    list)
        list_aliases
        ;;
    load)
        load_aliases
        ;;
    *)
        echo "用法: $0 {add|remove|list|load} [别名] [命令]"
        ;;
esac
```

### 3. 项目特定别名
```bash
# 项目专用别名（在项目目录下）
if [ -f ".project_aliases" ]; then
    source .project_aliases
fi

# .project_aliases 示例内容
alias build='npm run build'
alias test='npm test'
alias deploy='npm run deploy'
alias logs='tail -f logs/app.log'
alias db='mysql -u root myproject'
```

### 4. 智能别名
```bash
# 根据参数数量决定行为
alias grep='grep --color=auto'
alias egrep='egrep --color=auto'
alias fgrep='fgrep --color=auto'

# 带确认的危险操作
alias rm='rm -i'
alias cp='cp -i'
alias mv='mv -i'

# 平台特定的别名
case "$(uname -s)" in
    Linux)
        alias open='xdg-open'
        ;;
    Darwin)
        alias open='open'
        ;;
    CYGWIN*|MINGW32*|MSYS*)
        alias open='cygstart'
        ;;
esac
```

### 5. 别名分组管理
```bash
# 系统管理别名
alias sysup='sudo apt update && sudo apt upgrade'
alias sysclean='sudo apt autoremove && sudo apt autoclean'
alias syslog='sudo tail -f /var/log/syslog'

# 开发别名
alias py='python3'
alias pip='python3 -m pip'
alias venv='python3 -m venv'
alias activate='source venv/bin/activate'

# Docker别名
alias d='docker'
alias dc='docker-compose'
alias dps='docker ps'
alias dlog='docker logs'
```

### 6. 别名维护
```bash
# 检查别名冲突
check_alias_conflicts() {
    echo "检查别名冲突..."
    alias | while read line; do
        name=$(echo "$line" | cut -d= -f1 | sed 's/^alias //')
        if command -v "$name" >/dev/null 2>&1; then
            echo "⚠️  别名 '$name' 与命令冲突"
        fi
    done
}

# 清理无效别名
clean_invalid_aliases() {
    echo "清理无效别名..."
    tmp_file=$(mktemp)
    alias | while read line; do
        name=$(echo "$line" | cut -d= -f1 | sed 's/^alias //')
        cmd=$(echo "$line" | cut -d= -f2- | tr -d "'")
        if echo "$cmd" | xargs which >/dev/null 2>&1; then
            echo "$line" >> "$tmp_file"
        else
            echo "移除无效别名: $name"
        fi
    done
    mv "$tmp_file" ~/.bashrc
}
```

## ⚠️ 注意事项

1. **作用域限制**：别名只在当前shell会话中有效
2. **优先级问题**：别名优先于外部命令，可能造成混淆
3. **递归问题**：别名定义中不能引用自身
4. **参数传递**：复杂参数传递需要使用函数
5. **可移植性**：别名在不同shell中可能表现不同

## 🔗 相关命令

- `unalias` - 删除别名
- `type` - 显示命令类型
- `which` - 显示命令位置
- `function` - 定义函数
- `source` - 加载配置文件

## 📚 学习路径

1. 理解别名的基本概念和语法
2. 掌握简单别名的创建和使用
3. 学习复杂别名和函数式别名
4. 理解别名的持久化和管理
5. 掌握最佳实践和注意事项

## 🎯 实际应用场景

- **提高效率**：简化常用命令
- **安全保护**：为危险命令添加确认
- **环境适配**：根据系统调整命令
- **项目管理**：项目特定的命令集合

## 🎯 如果只记这一条命令

**最核心用法**: `alias ll='ls -la'`
- **用途**: 创建命令别名，将复杂命令简化为短命令
- **为什么**: 这是最实用的命令简化工具，提高工作效率
- **示例**: 
  ```bash
  alias ll='ls -la'
  # 创建ll别名，输入ll等同于输入ls -la
  ```
