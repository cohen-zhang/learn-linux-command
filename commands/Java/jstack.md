# jstack - Java Stack Trace Tool

## 📖 命令概述

`jstack` 是 JDK 自带的命令行工具，用于生成 Java 虚拟机中所有线程的堆栈跟踪信息。主要用于诊断线程死锁、线程阻塞、CPU 使用率高等问题。

## 🔧 基本语法

```bash
jstack [options] <pid>
jstack [options] <executable> <core>
jstack [options] [server_id@]<remote server IP or hostname>
```

## 🎯 常用选项

| 选项 | 说明 |
|------|------|
| `-F` | 强制生成线程转储，即使 jstack 被挂起 |
| `-l` | 长格式，显示锁信息 |
| `-m` | 混合模式，显示 Java 和 C/C++ 混合的堆栈 |
| `-h` | 显示帮助信息 |

## 💡 最佳实践

### 1. 基本使用
```bash
# 获取进程的线程转储
jstack <pid>

# 获取详细的锁信息 lock
jstack -l <pid>

# 强制生成线程转储（适用于进程无响应的情况）
jstack -F <pid>
```

### 2. 保存输出到文件
```bash
# 将线程转储保存到文件
jstack <pid> > thread_dump.txt

# 带时间戳的文件名
jstack <pid> > thread_dump_$(date +%Y%m%d_%H%M%S).txt
```

### 3. 定期收集线程转储
```bash
# 每5秒收集一次，共收集10次
for i in {1..10}; do
    jstack <pid> > thread_dump_$i.txt
    sleep 5
done
```

## 📊 实际示例

### 示例1：分析死锁情况
```bash
# 获取进程ID
ps -ef | grep java

# 生成线程转储
jstack -l 12345 > deadlock_analysis.txt

# 查看文件内容
cat deadlock_analysis.txt
```

**输出分析要点：**
- 查找 "Found deadlock" 关键字
- 检查 "waiting to lock" 和 "locked" 信息
- 分析线程状态和锁持有情况

### 示例2：分析高CPU使用率
```bash
# 获取占用CPU最高的Java进程
top -p $(pgrep -d',' java)

# 生成线程转储
jstack -l <pid> > high_cpu_analysis.txt

# 结合top命令查看线程CPU使用情况
top -H -p <pid>
```

### 示例3：分析线程阻塞
```bash
# 生成详细线程转储
jstack -l <pid> > blocked_threads.txt

# 查找BLOCKED状态的线程
grep "BLOCKED" blocked_threads.txt

# 查找等待锁的线程
grep "waiting to lock" blocked_threads.txt
```

## 🔍 常见问题分析

### 1. 死锁检测
```bash
# 查找死锁信息
grep -A 20 "Found deadlock" thread_dump.txt

# 分析锁的持有和等待关系
grep -E "(locked|waiting to lock)" thread_dump.txt
```

### 2. 线程状态分析
```bash
# 统计各种线程状态
grep "java.lang.Thread.State" thread_dump.txt | sort | uniq -c

# 查找RUNNABLE状态的线程
grep -A 5 "RUNNABLE" thread_dump.txt
```

### 3. 锁竞争分析
```bash
# 查找等待时间最长的线程
grep -B 2 -A 3 "waiting to lock" thread_dump.txt

# 分析特定锁的竞争情况
grep -A 10 "locked.*<0x[0-9a-f]*>" thread_dump.txt
```

## ⚠️ 注意事项

1. **权限要求**：需要与目标进程相同的用户权限
2. **性能影响**：在生产环境中谨慎使用，可能影响应用性能
3. **输出大小**：线程转储文件可能很大，注意磁盘空间
4. **JVM版本**：不同JVM版本的输出格式可能有差异

## 🚀 高级技巧

### 1. 结合其他工具
```bash
# 结合jstat查看GC状态
jstat -gc <pid> 1000 10

# 结合jmap生成堆转储
jmap -dump:format=b,file=heap.hprof <pid>
```

### 2. 自动化监控脚本
```bash
#!/bin/bash
PID=$1
INTERVAL=${2:-10}
COUNT=${3:-6}

echo "开始监控进程 $PID，间隔 ${INTERVAL}秒，共 $COUNT 次"

for i in $(seq 1 $COUNT); do
    echo "第 $i 次收集线程转储..."
    jstack -l $PID > thread_dump_$(date +%Y%m%d_%H%M%S).txt
    sleep $INTERVAL
done

echo "监控完成"
```

### 3. 实时监控
```bash
# 实时监控线程状态变化
watch -n 5 'jstack <pid> | grep "java.lang.Thread.State" | sort | uniq -c'
```

## 📚 相关命令

- `jps` - 列出Java进程
- `jmap` - 生成堆转储
- `jstat` - 查看JVM统计信息
- `top -H` - 查看线程级别的系统资源使用情况

## 🔗 参考资料

- [Oracle JDK 官方文档](https://docs.oracle.com/en/java/javase/)
- [Java 性能调优指南](https://docs.oracle.com/javase/8/docs/technotes/guides/troubleshoot/)
- [JVM 故障排除最佳实践](https://docs.oracle.com/javase/8/docs/technotes/guides/troubleshoot/)



