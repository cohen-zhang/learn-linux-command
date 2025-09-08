# kill - 发送信号到进程

`kill` 命令用于向进程发送信号，最常用于终止进程，是进程管理的重要工具。

## 📖 语法

```bash
kill [选项] 进程ID...
kill -信号 进程ID
kill -s 信号名 进程ID
```

## 🔧 常用信号

| 信号 | 数值 | 说明 |
|------|------|------|
| `SIGTERM` | 15 | 终止进程（默认，可被捕获） |
| `SIGKILL` | 9 | 强制终止进程（不可被捕获） |
| `SIGINT` | 2 | 中断进程（Ctrl+C） |
| `SIGSTOP` | 19 | 停止进程 |
| `SIGCONT` | 18 | 继续运行停止的进程 |
| `SIGHUP` | 1 | 挂起信号（重新加载配置） |

## 💡 使用示例

### 1. 终止进程（优雅终止）
```bash
kill 1234
# 或者明确指定信号
kill -TERM 1234
```

### 2. 强制终止进程
```bash
kill -9 1234
# 或者
kill -KILL 1234
```

### 3. 按名称终止进程
```bash
# 使用pkill（推荐）
pkill firefox

# 或者使用killall
killall firefox
```

### 4. 终止进程组
```bash
# 终止进程组
kill -TERM -1234

# 终止所有子进程
kill -TERM 0
```

### 5. 重新启动服务
```bash
# 重新加载配置文件
kill -HUP $(pgrep nginx)

# 重启进程
kill -TERM $(pgrep apache2)
sleep 2
# 启动新进程
apache2ctl start
```

### 6. 停止和继续进程
```bash
# 停止进程
kill -STOP 1234

# 继续运行
kill -CONT 1234
```

### 7. 批量终止进程
```bash
# 终止所有Python进程
pkill python

# 终止特定用户的进程
pkill -u username

# 终止包含特定字符串的进程
pkill -f "my_script.py"
```

### 8. 进程清理脚本
```bash
#!/bin/bash
# 进程清理脚本

echo "=== 进程清理工具 ==="

# 查找僵尸进程
ZOMBIES=$(ps aux | awk '{print $8}' | grep -c "Z")
if [ "$ZOMBIES" -gt 0 ]; then
    echo "发现 $ZOMBIES 个僵尸进程"
    ps aux | awk '$8=="Z" {print $2, $11}'
fi

# 终止无响应进程
echo "检查无响应进程..."
ps aux | grep -E "(D|T)" | grep -v grep

# 清理用户进程（谨慎使用）
read -p "是否终止所有 $USER 的进程？(y/N): " answer
if [ "$answer" = "y" ] || [ "$answer" = "Y" ]; then
    pkill -u "$USER"
fi
```

### 9. 优雅关闭应用
```bash
# 优雅终止Java应用
kill -TERM $(pgrep java)

# 等待进程退出
sleep 5

# 如果还没退出，强制终止
if pgrep java > /dev/null; then
    kill -9 $(pgrep java)
    echo "强制终止了Java进程"
fi
```

### 10. 进程调试
```bash
# 发送调试信号
kill -USR1 $(pgrep myapp)  # 用户定义信号1
kill -USR2 $(pgrep myapp)  # 用户定义信号2

# 中断进程（模拟Ctrl+C）
kill -INT 1234
```

## 🏆 最佳实践

### 1. 安全的进程终止顺序
```bash
#!/bin/bash
# 安全的进程终止函数

safe_kill() {
    local pid=$1
    local name=${2:-"process"}

    echo "正在终止 $name (PID: $pid)..."

    # 1. 发送TERM信号
    kill -TERM "$pid" 2>/dev/null

    # 2. 等待5秒
    for i in {1..5}; do
        if ! kill -0 "$pid" 2>/dev/null; then
            echo "$name 已成功终止"
            return 0
        fi
        echo -n "."
        sleep 1
    done

    # 3. 如果还没终止，发送KILL信号
    echo ""
    echo "进程未响应TERM信号，发送KILL信号..."
    kill -KILL "$pid" 2>/dev/null

    if [ $? -eq 0 ]; then
        echo "$name 已强制终止"
    else
        echo "无法终止 $name"
        return 1
    fi
}

# 使用示例
safe_kill 1234 "nginx"
```

### 2. 批量进程管理
```bash
# 终止所有匹配的进程
pkill -f "python.*script"

# 终止特定用户的进程
sudo pkill -u baduser

# 终止超过一定时间的进程
ps -eo pid,etimes,comm | awk '$2 > 3600 {print $1}' | xargs kill -TERM
```

### 3. 服务管理
```bash
# 重启服务
systemctl restart nginx
# 或者手动方式
kill -TERM $(pgrep nginx)
sleep 2
nginx

# 重新加载配置
kill -HUP $(pgrep nginx)
```

### 4. 监控和告警
```bash
#!/bin/bash
# 进程监控脚本

PROCESS_NAME="myapp"
MAX_MEMORY=500  # MB
MAX_TIME=3600   # 秒

while true; do
    # 检查进程是否存在
    if ! pgrep "$PROCESS_NAME" > /dev/null; then
        echo "$(date): $PROCESS_NAME 进程不存在，正在重启..."
        /path/to/myapp &
        continue
    fi

    # 检查内存使用
    MEM_USAGE=$(ps -o pid,ppid,pmem,comm -C "$PROCESS_NAME" | awk 'NR>1 {print $3}' | head -1)
    if (( $(echo "$MEM_USAGE > $MAX_MEMORY" | bc -l) )); then
        echo "$(date): $PROCESS_NAME 内存使用过高 ($MEM_USAGE%)，重启进程..."
        pkill "$PROCESS_NAME"
        sleep 2
        /path/to/myapp &
    fi

    # 检查运行时间
    START_TIME=$(ps -o pid,lstart -C "$PROCESS_NAME" | awk 'NR>1 {print $2,$3,$4,$5,$6}')
    if [ -n "$START_TIME" ]; then
        CURRENT_TIME=$(date +%s)
        START_SECONDS=$(date -d "$START_TIME" +%s)
        RUNTIME=$((CURRENT_TIME - START_SECONDS))

        if [ "$RUNTIME" -gt "$MAX_TIME" ]; then
            echo "$(date): $PROCESS_NAME 运行时间过长 ($RUNTIME 秒)，重启进程..."
            pkill "$PROCESS_NAME"
            sleep 2
            /path/to/myapp &
        fi
    fi

    sleep 60
done
```

### 5. 进程树管理
```bash
# 终止进程树
kill_process_tree() {
    local pid=$1

    # 获取所有子进程
    local children=$(pgrep -P "$pid")

    # 递归终止子进程
    for child in $children; do
        kill_process_tree "$child"
    done

    # 终止父进程
    kill -TERM "$pid" 2>/dev/null
}

# 使用示例
kill_process_tree 1234
```

## ⚠️ 注意事项

1. **信号选择**：TERM信号允许进程清理，KILL信号强制终止
2. **权限问题**：只能终止自己或root进程
3. **进程组**：负数PID表示进程组
4. **僵尸进程**：只能通过终止父进程来清理僵尸进程
5. **系统进程**：谨慎终止系统关键进程

## 🔗 相关命令

- `pkill` - 按名称或属性终止进程
- `killall` - 按名称终止进程
- `pgrep` - 查找进程
- `ps` - 显示进程状态
- `top` - 进程监控

## 📚 学习路径

1. 掌握基本用法：`kill PID`
2. 理解不同信号：TERM, KILL, STOP, CONT
3. 学习按名称终止：`pkill`, `killall`
4. 掌握进程管理脚本
5. 理解进程生命周期

## 🎯 实际应用场景

- **服务管理**：启动、停止、重启服务
- **资源控制**：终止占用过多资源的进程
- **自动化运维**：脚本化进程管理
- **系统维护**：清理异常进程

## 🎯 如果只记这一条命令

**最核心用法**: `kill -9 PID`
- **用途**: 强制终止指定PID的进程
- **为什么**: 这是最彻底的进程终止命令，当普通kill无效时使用
- **示例**: 
  ```bash
  kill -9 1234
  # 强制终止PID为1234的进程
  ```
