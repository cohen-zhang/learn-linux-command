# jmap - Java Memory Map Tool

## 📖 命令概述

`jmap` 是 JDK 自带的命令行工具，用于生成 Java 虚拟机的内存映射信息，包括堆内存使用情况、对象统计、类加载信息等。主要用于内存泄漏分析、堆转储生成和内存使用优化。

## 🔧 基本语法

```bash
jmap [options] <pid>
jmap [options] <executable> <core>
jmap [options] [server_id@]<remote server IP or hostname>
```

## 🎯 常用选项

| 选项 | 说明 |
|------|------|
| `-dump:format=b,file=<filename>` | 生成二进制格式的堆转储文件 |
| `-histo[:live]` | 显示堆内存中对象的统计信息，:live 只统计存活对象 |
| `-clstats` | 显示类加载器统计信息 |
| `-finalizerinfo` | 显示等待终结的对象信息 |
| `-F` | 强制生成堆转储，即使 jmap 被挂起 |
| `-h` | 显示帮助信息 |

## 💡 最佳实践

### 1. 基本使用
```bash
# 查看堆内存对象统计
jmap -histo <pid>

# 查看存活对象统计
jmap -histo:live <pid>

# 生成堆转储文件
jmap -dump:format=b,file=heap.hprof <pid>
```

### 2. 保存输出到文件
```bash
# 将对象统计保存到文件
jmap -histo <pid> > object_stats.txt

# 生成带时间戳的堆转储文件
jmap -dump:format=b,file=heap_$(date +%Y%m%d_%H%M%S).hprof <pid>
```

### 3. 定期收集内存信息
```bash
# 每10分钟收集一次对象统计，共收集6次
for i in {1..6}; do
    jmap -histo <pid> > object_stats_$i.txt
    sleep 600
done
```

## 📊 实际示例

### 示例1：分析内存使用情况
```bash
# 获取进程ID
ps -ef | grep java

# 查看对象统计
jmap -histo 12345

# 保存到文件进行分析
jmap -histo 12345 > memory_analysis.txt
```

**输出分析要点：**
- 查找占用内存最多的类
- 检查对象数量是否异常增长
- 分析内存泄漏的潜在原因

### 示例2：生成堆转储进行深度分析
```bash
# 生成堆转储文件
jmap -dump:format=b,file=heap_analysis.hprof <pid>

# 检查文件大小
ls -lh heap_analysis.hprof

# 使用MAT或JProfiler等工具分析
# mat -data workspace heap_analysis.hprof
```

### 示例3：分析类加载器信息
```bash
# 查看类加载器统计
jmap -clstats <pid> > classloader_stats.txt

# 分析类加载器内存占用
grep -E "(ClassLoader|Classes|Bytes)" classloader_stats.txt
```

### 示例4：分析终结器队列
```bash
# 查看等待终结的对象
jmap -finalizerinfo <pid> > finalizer_info.txt

# 分析终结器队列长度
grep "Finalizer" finalizer_info.txt
```

## 🔍 常见问题分析

### 1. 内存泄漏检测
```bash
# 比较两次对象统计的差异
jmap -histo:live <pid> > stats_1.txt
sleep 300  # 等待5分钟
jmap -histo:live <pid> > stats_2.txt

# 分析对象数量变化
diff stats_1.txt stats_2.txt
```

### 2. 大对象分析
```bash
# 查找占用内存最多的对象
jmap -histo <pid> | head -20

# 分析特定类的对象
jmap -histo <pid> | grep "com.example.LargeObject"
```

### 3. 内存使用趋势分析
```bash
# 创建监控脚本
#!/bin/bash
PID=$1
INTERVAL=${2:-300}  # 5分钟
COUNT=${3:-12}      # 1小时

for i in $(seq 1 $COUNT); do
    echo "第 $i 次收集内存统计..."
    jmap -histo $PID > memory_stats_$(date +%Y%m%d_%H%M%S).txt
    sleep $INTERVAL
done
```

## ⚠️ 注意事项

1. **性能影响**：生成堆转储会暂停应用，影响性能
2. **磁盘空间**：堆转储文件可能很大，确保有足够磁盘空间
3. **权限要求**：需要与目标进程相同的用户权限
4. **JVM版本**：不同JVM版本的输出格式可能有差异
5. **生产环境**：在生产环境中谨慎使用，建议在维护窗口期执行

## 🚀 高级技巧

### 1. 结合其他工具
```bash
# 结合jstat查看GC状态
jstat -gc <pid> 1000 10

# 结合jstack分析线程状态
jstack -l <pid> > thread_dump.txt

# 结合top查看系统资源使用
top -p <pid>
```

### 2. 自动化内存监控
```bash
#!/bin/bash
PID=$1
THRESHOLD=${2:-80}  # 内存使用率阈值

while true; do
    # 获取内存使用率
    MEMORY_USAGE=$(jstat -gc $PID | tail -1 | awk '{print $3+$4}')
    
    if (( $(echo "$MEMORY_USAGE > $THRESHOLD" | bc -l) )); then
        echo "内存使用率过高: $MEMORY_USAGE%"
        echo "生成堆转储..."
        jmap -dump:format=b,file=heap_$(date +%Y%m%d_%H%M%S).hprof $PID
        break
    fi
    
    sleep 60
done
```

### 3. 内存泄漏检测脚本
```bash
#!/bin/bash
PID=$1
BASELINE_FILE="baseline_stats.txt"
CURRENT_FILE="current_stats.txt"

# 生成基线统计
echo "生成基线统计..."
jmap -histo:live $PID > $BASELINE_FILE

# 等待一段时间
echo "等待5分钟..."
sleep 300

# 生成当前统计
echo "生成当前统计..."
jmap -histo:live $PID > $CURRENT_FILE

# 分析差异
echo "分析对象数量变化..."
awk 'NR>1 {print $2, $3}' $BASELINE_FILE | sort > baseline_sorted.txt
awk 'NR>1 {print $2, $3}' $CURRENT_FILE | sort > current_sorted.txt

# 比较差异
join -a 1 -a 2 baseline_sorted.txt current_sorted.txt | \
awk '{if($2!=$3) print $1, $2, $3, $3-$2}' | \
sort -k4 -nr | head -10
```

### 4. 实时内存监控
```bash
# 实时监控对象数量变化
watch -n 10 'jmap -histo <pid> | head -15'

# 监控堆内存使用
watch -n 5 'jstat -gc <pid> | tail -1'
```

## 📚 相关命令

- `jps` - 列出Java进程
- `jstack` - 生成线程转储
- `jstat` - 查看JVM统计信息
- `jhat` - 分析堆转储文件
- `MAT` - Memory Analyzer Tool，分析堆转储

## 🔗 参考资料

- [Oracle JDK 官方文档](https://docs.oracle.com/en/java/javase/)
- [Java 内存管理最佳实践](https://docs.oracle.com/javase/8/docs/technotes/guides/troubleshoot/)
- [JVM 调优指南](https://docs.oracle.com/javase/8/docs/technotes/guides/vm/)
- [MAT 使用指南](https://www.eclipse.org/mat/)



