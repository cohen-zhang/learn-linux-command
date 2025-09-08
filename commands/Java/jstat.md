# jstat - Java Statistics Monitoring Tool

## 📖 命令概述

`jstat` 是 JDK 自带的命令行工具，用于监控 Java 虚拟机的各种统计信息，包括垃圾收集、类加载、JIT编译等。它是实时监控JVM性能的重要工具，可以帮助诊断性能问题和优化JVM参数。

## 🔧 基本语法

```bash
jstat [generalOption | outputOptions vmid [interval[s|ms] [count]]]
```

## 🎯 常用选项

### 通用选项
| 选项 | 说明 |
|------|------|
| `-help` | 显示帮助信息 |
| `-options` | 显示可用的统计选项 |

### 输出选项
| 选项 | 说明 |
|------|------|
| `-class` | 类加载统计 |
| `-compiler` | JIT编译器统计 |
| `-gc` | 垃圾收集统计 |
| `-gccapacity` | 垃圾收集容量统计 |
| `-gccause` | 垃圾收集原因统计 |
| `-gcnew` | 新生代垃圾收集统计 |
| `-gcnewcapacity` | 新生代容量统计 |
| `-gcold` | 老年代垃圾收集统计 |
| `-gcoldcapacity` | 老年代容量统计 |
| `-gcmetacapacity` | 元空间容量统计 |
| `-gcutil` | 垃圾收集统计摘要 |
| `-printcompilation` | JIT编译统计 |

## 💡 最佳实践

### 1. 基本使用
```bash
# 查看所有可用的统计选项
jstat -options

# 查看垃圾收集统计（每1秒一次，共10次）
jstat -gc <pid> 1000 10

# 查看类加载统计
jstat -class <pid>
```

### 2. 实时监控
```bash
# 持续监控垃圾收集状态
jstat -gc <pid> 1000

# 监控JVM整体状态
jstat -gcutil <pid> 1000
```

### 3. 保存监控数据
```bash
# 将监控数据保存到文件
jstat -gc <pid> 1000 60 > gc_stats.log

# 带时间戳的文件名
jstat -gc <pid> 1000 60 > gc_stats_$(date +%Y%m%d_%H%M%S).log
```

## 📊 实际示例

### 示例1：垃圾收集统计
```bash
# 基本GC统计
jstat -gc <pid>

# 输出示例：
# S0C    S1C    S0U    S1U      EC       EU        OC         OU       MC     MU    CCSC   CCSU   YGC     YGCT    FGC    FGCT     GCT   
# 5120.0 5120.0  0.0   5120.0 32768.0  32768.0   65536.0     0.0     4480.0  776.9  512.0   75.9       0    0.000     0    0.000    0.000
```

**字段说明：**
- `S0C/S1C`: Survivor 0/1区容量
- `S0U/S1U`: Survivor 0/1区使用量
- `EC/EU`: Eden区容量/使用量
- `OC/OU`: 老年代容量/使用量
- `MC/MU`: 元空间容量/使用量
- `YGC/YGCT`: 年轻代GC次数/时间
- `FGC/FGCT`: Full GC次数/时间

### 示例2：GC容量统计
```bash
# GC容量统计
jstat -gccapacity <pid>

# 输出示例：
#  NGCMN    NGCMX     NGC     S0C   S1C       EC      OGCMN      OGCMX       OGC         OC       MCMN     MCMX      MC     CCSMN    CCSMX     CCSC    YGC    FGC 
# 5120.0  5120.0  5120.0  5120.0 5120.0  32768.0    65536.0    65536.0    65536.0    65536.0      0.0  1056768.0  4480.0      0.0  1048576.0    512.0      0     0
```

### 示例3：GC原因统计
```bash
# GC原因统计
jstat -gccause <pid>

# 输出示例：
# S0     S1     E      O      M     CCS    YGC     YGCT    FGC    FGCT     GCT    LGCC                 GCC                 
#  0.00  50.00  50.00   0.00  17.33  14.84      0    0.000     0    0.000    0.000 No GC                No GC
```

### 示例4：类加载统计
```bash
# 类加载统计
jstat -class <pid>

# 输出示例：
# Loaded  Bytes  Unloaded  Bytes     Time   
#    127  247.5        0     0.0       0.01
```

## 🔍 常见问题分析

### 1. 内存泄漏检测
```bash
# 监控老年代使用情况
jstat -gc <pid> 5000 | awk '{print $8, $9, $12, $13}'

# 分析Full GC频率
jstat -gc <pid> 1000 | awk '{print $12, $13}'
```

### 2. GC性能分析
```bash
# 监控GC暂停时间
jstat -gc <pid> 1000 | awk '{print $11, $13, $15}'

# 分析GC效率
jstat -gcutil <pid> 1000
```

### 3. 内存分配分析
```bash
# 监控Eden区分配速率
jstat -gc <pid> 1000 | awk '{print $6, $7}'

# 分析对象晋升到老年代的速率
jstat -gc <pid> 1000 | awk '{print $8, $9}'
```

## 🚀 高级技巧

### 1. 自动化监控脚本
```bash
#!/bin/bash
PID=$1
INTERVAL=${2:-5000}  # 5秒
DURATION=${3:-3600}  # 1小时

echo "开始监控进程 $PID，间隔 ${INTERVAL}ms，持续 $DURATION 秒"

# 创建输出目录
OUTPUT_DIR="jstat_logs_$(date +%Y%m%d_%H%M%S)"
mkdir -p $OUTPUT_DIR

# 启动各种监控
jstat -gc $PID $INTERVAL > $OUTPUT_DIR/gc.log &
jstat -class $PID $INTERVAL > $OUTPUT_DIR/class.log &
jstat -compiler $PID $INTERVAL > $OUTPUT_DIR/compiler.log &

# 等待指定时间
sleep $DURATION

# 停止监控
pkill -f "jstat.*$PID"

echo "监控完成，日志保存在 $OUTPUT_DIR"
```

### 2. 性能阈值监控
```bash
#!/bin/bash
PID=$1
THRESHOLD=${2:-80}  # 内存使用率阈值

while true; do
    # 获取老年代使用率
    OLD_GEN_USAGE=$(jstat -gcutil $PID | tail -1 | awk '{print $4}')
    
    if (( $(echo "$OLD_GEN_USAGE > $THRESHOLD" | bc -l) )); then
        echo "警告: 老年代使用率过高: ${OLD_GEN_USAGE}%"
        echo "时间: $(date)"
        
        # 生成详细报告
        jstat -gc $PID > gc_report_$(date +%Y%m%d_%H%M%S).txt
        jstat -gccause $PID > gccause_report_$(date +%Y%m%d_%H%M%S).txt
    fi
    
    sleep 30
done
```

### 3. GC性能分析脚本
```bash
#!/bin/bash
PID=$1
SAMPLE_COUNT=${2:-100}

echo "收集 $SAMPLE_COUNT 个GC性能样本..."

# 收集GC统计
jstat -gc $PID 1000 $SAMPLE_COUNT > gc_samples.txt

echo "分析GC性能..."

# 计算平均GC时间
AVG_YGCT=$(awk 'NR>1 {sum+=$11; count++} END {print sum/count}' gc_samples.txt)
AVG_FGCT=$(awk 'NR>1 {sum+=$13; count++} END {print sum/count}' gc_samples.txt)

echo "平均Young GC时间: ${AVG_YGCT} 秒"
echo "平均Full GC时间: ${AVG_FGCT} 秒"

# 计算GC频率
YGC_COUNT=$(awk 'NR>1 {print $10}' gc_samples.txt | tail -1)
FGC_COUNT=$(awk 'NR>1 {print $12}' gc_samples.txt | tail -1)

echo "Young GC总次数: $YGC_COUNT"
echo "Full GC总次数: $FGC_COUNT"

# 分析内存使用趋势
echo "内存使用趋势分析:"
awk 'NR>1 {print $6, $8}' gc_samples.txt | tail -10
```

### 4. 实时性能监控面板
```bash
#!/bin/bash
PID=$1

echo "=== JVM性能监控面板 ==="
echo "进程ID: $PID"
echo "时间: $(date)"
echo

while true; do
    clear
    echo "=== JVM性能监控面板 ==="
    echo "进程ID: $PID"
    echo "时间: $(date)"
    echo
    
    echo "--- GC统计 ---"
    jstat -gcutil $PID | tail -1
    
    echo
    echo "--- 内存使用 ---"
    jstat -gc $PID | tail -1 | awk '{print "Eden: " $6 "/" $5 " MB, Old: " $8 "/" $7 " MB"}'
    
    echo
    echo "--- 类加载 ---"
    jstat -class $PID | tail -1
    
    echo
    echo "按 Ctrl+C 退出"
    sleep 2
done
```

### 5. 性能报告生成
```bash
#!/bin/bash
PID=$1
REPORT_FILE="jvm_performance_report_$(date +%Y%m%d_%H%M%S).txt"

echo "生成JVM性能报告..." > $REPORT_FILE

echo "=== JVM基本信息 ===" >> $REPORT_FILE
jps -lv | grep $PID >> $REPORT_FILE

echo -e "\n=== GC统计 ===" >> $REPORT_FILE
jstat -gc $PID >> $REPORT_FILE

echo -e "\n=== GC容量 ===" >> $REPORT_FILE
jstat -gccapacity $PID >> $REPORT_FILE

echo -e "\n=== 类加载统计 ===" >> $REPORT_FILE
jstat -class $PID >> $REPORT_FILE

echo -e "\n=== JIT编译统计 ===" >> $REPORT_FILE
jstat -compiler $PID >> $REPORT_FILE

echo "报告已生成: $REPORT_FILE"
```

## ⚠️ 注意事项

1. **性能影响**：频繁的统计收集可能影响应用性能
2. **数据准确性**：统计信息是采样数据，可能存在延迟
3. **JVM版本**：不同JVM版本的统计选项和输出格式可能有差异
4. **权限要求**：需要访问目标JVM进程的权限

## 📚 相关命令

- `jps` - 列出Java进程
- `jstack` - 生成线程转储
- `jmap` - 生成堆转储
- `jinfo` - 查看JVM配置信息
- `jhat` - 分析堆转储文件

## 🔗 参考资料

- [Oracle JDK 官方文档](https://docs.oracle.com/en/java/javase/)
- [JVM 性能调优指南](https://docs.oracle.com/javase/8/docs/technotes/guides/vm/)
- [Java 垃圾收集调优](https://docs.oracle.com/javase/8/docs/technotes/guides/vm/gctuning/)
- [JVM 监控最佳实践](https://docs.oracle.com/javase/8/docs/technotes/guides/troubleshoot/)



