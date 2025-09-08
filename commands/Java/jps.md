# jps - Java Process Status Tool

## 📖 命令概述

`jps` 是 JDK 自带的命令行工具，用于列出目标系统上已启动的 Java 虚拟机进程。它是 Java 故障排除和性能监控的基础工具，可以显示进程ID、主类名和JVM参数等信息。

## 🔧 基本语法

```bash
jps [options] [hostid]
```

## 🎯 常用选项

| 选项 | 说明 |
|------|------|
| `-q` | 只显示进程ID，不显示主类名 |
| `-m` | 显示传递给主方法的参数 |
| `-l` | 显示主类的完整包名 |
| `-v` | 显示传递给JVM的参数 |
| `-V` | 显示传递给JVM的参数（简化版本） |
| `-J<option>` | 将选项传递给JVM |

## 💡 最佳实践

### 1. 基本使用
```bash
# 列出所有Java进程
jps

# 只显示进程ID
jps -q

# 显示完整信息
jps -lv
```

### 2. 查找特定进程
```bash
# 查找包含特定关键词的进程
jps -l | grep "spring"

# 查找特定主类的进程
jps -l | grep "com.example.MainClass"
```

### 3. 结合其他命令使用
```bash
# 结合ps命令获取更多信息
jps -lv | awk '{print $1}' | xargs ps -p

# 结合netstat查看端口占用
jps -lv | awk '{print $1}' | xargs -I {} sh -c 'echo "PID: {}"; netstat -tlnp | grep {}'
```

## 📊 实际示例

### 示例1：查看所有Java进程
```bash
# 基本列表
jps

# 输出示例：
# 12345 MainClass
# 67890 SpringBootApplication
# 11111 Tomcat
```

### 示例2：查看进程详细信息
```bash
# 显示JVM参数
jps -v

# 输出示例：
# 12345 MainClass -Xmx2g -Xms1g -XX:+UseG1GC
# 67890 SpringBootApplication -Dspring.profiles.active=prod
```

### 示例3：查找特定应用
```bash
# 查找Spring Boot应用
jps -l | grep "spring"

# 查找Tomcat应用
jps -l | grep "tomcat"

# 查找自定义应用
jps -l | grep "com.mycompany"
```

### 示例4：批量操作进程
```bash
# 获取所有Java进程ID
PIDS=$(jps -q)

# 批量检查进程状态
for pid in $PIDS; do
    echo "检查进程 $pid..."
    ps -p $pid -o pid,ppid,cmd
done
```

## 🔍 常见使用场景

### 1. 进程监控
```bash
# 监控Java进程数量
watch -n 5 'jps | wc -l'

# 监控特定进程是否存在
while true; do
    if jps | grep -q "MyApplication"; then
        echo "应用正在运行: $(date)"
    else
        echo "应用已停止: $(date)"
    fi
    sleep 10
done
```

### 2. 性能分析准备
```bash
# 获取进程ID用于jstack
PID=$(jps -l | grep "MyApplication" | awk '{print $1}')
if [ ! -z "$PID" ]; then
    echo "生成线程转储..."
    jstack -l $PID > thread_dump.txt
else
    echo "应用未找到"
fi
```

### 3. 内存分析准备
```bash
# 获取进程ID用于jmap
PID=$(jps -l | grep "MyApplication" | awk '{print $1}')
if [ ! -z "$PID" ]; then
    echo "生成堆转储..."
    jmap -dump:format=b,file=heap.hprof $PID
else
    echo "应用未找到"
fi
```

## 🚀 高级技巧

### 1. 自动化监控脚本
```bash
#!/bin/bash
APP_NAME=$1
CHECK_INTERVAL=${2:-30}

echo "开始监控应用: $APP_NAME"

while true; do
    PID=$(jps -l | grep "$APP_NAME" | awk '{print $1}')
    
    if [ ! -z "$PID" ]; then
        echo "$(date): 应用运行中 (PID: $PID)"
        
        # 检查进程状态
        if ps -p $PID > /dev/null 2>&1; then
            echo "  进程状态: 正常"
        else
            echo "  进程状态: 异常"
        fi
    else
        echo "$(date): 应用未运行"
    fi
    
    sleep $CHECK_INTERVAL
done
```

### 2. 进程健康检查
```bash
#!/bin/bash
# 检查所有Java进程的健康状态

echo "=== Java进程健康检查 ==="
echo "时间: $(date)"
echo

jps -lv | while read line; do
    PID=$(echo $line | awk '{print $1}')
    CLASS=$(echo $line | awk '{print $2}')
    
    if [ ! -z "$PID" ]; then
        echo "进程: $CLASS (PID: $PID)"
        
        # 检查进程状态
        if ps -p $PID > /dev/null 2>&1; then
            echo "  状态: 运行中"
            
            # 检查内存使用
            MEMORY=$(ps -p $PID -o rss= | awk '{print $1/1024}')
            echo "  内存使用: ${MEMORY} MB"
            
            # 检查CPU使用
            CPU=$(ps -p $PID -o %cpu=)
            echo "  CPU使用: ${CPU}%"
        else
            echo "  状态: 已停止"
        fi
        
        echo
    fi
done
```

### 3. 批量进程管理
```bash
#!/bin/bash
# 批量管理Java进程

ACTION=$1
APP_PATTERN=$2

case $ACTION in
    "start")
        echo "启动应用: $APP_PATTERN"
        # 启动逻辑
        ;;
    "stop")
        echo "停止应用: $APP_PATTERN"
        PIDS=$(jps -l | grep "$APP_PATTERN" | awk '{print $1}')
        for pid in $PIDS; do
            echo "停止进程 $pid..."
            kill $pid
        done
        ;;
    "restart")
        echo "重启应用: $APP_PATTERN"
        $0 stop "$APP_PATTERN"
        sleep 5
        $0 start "$APP_PATTERN"
        ;;
    "status")
        echo "应用状态: $APP_PATTERN"
        jps -lv | grep "$APP_PATTERN"
        ;;
    *)
        echo "用法: $0 {start|stop|restart|status} <app_pattern>"
        exit 1
        ;;
esac
```

### 4. 实时进程监控
```bash
# 实时监控Java进程状态
watch -n 2 'echo "=== $(date) ==="; echo "Java进程列表:"; jps -lv; echo; echo "系统资源使用:"; ps aux | grep java | grep -v grep'

# 监控特定进程的JVM参数变化
watch -n 5 'jps -v | grep "MyApplication"'
```

## ⚠️ 注意事项

1. **权限要求**：需要访问目标JVM进程的权限
2. **JVM版本**：不同JVM版本的输出格式可能有差异
3. **远程访问**：可以列出远程主机上的Java进程（需要适当配置）
4. **性能影响**：对目标进程影响很小，适合频繁使用

## 📚 相关命令

- `jstack` - 生成线程转储
- `jmap` - 生成堆转储
- `jstat` - 查看JVM统计信息
- `ps` - 查看系统进程
- `pgrep` - 根据名称查找进程

## 🔗 参考资料

- [Oracle JDK 官方文档](https://docs.oracle.com/en/java/javase/)
- [Java 故障排除指南](https://docs.oracle.com/javase/8/docs/technotes/guides/troubleshoot/)
- [JVM 监控最佳实践](https://docs.oracle.com/javase/8/docs/technotes/guides/vm/)



