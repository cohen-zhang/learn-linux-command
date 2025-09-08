# jinfo - Java Configuration Info Tool

## 📖 命令概述

`jinfo` 是 JDK 自带的命令行工具，用于查看和修改正在运行的 Java 虚拟机的配置参数。它可以显示JVM的系统属性、JVM标志参数，以及动态修改某些可写的JVM参数，是JVM调优和故障排除的重要工具。

## 🔧 基本语法

```bash
jinfo [option] <pid>
jinfo [option] <executable> <core>
jinfo [option] [server_id@]<remote server IP or hostname>
```

## 🎯 常用选项

| 选项 | 说明 |
|------|------|
| `-flag <name>` | 显示指定JVM标志的值 |
| `-flag [+|-]<name>` | 启用或禁用布尔型JVM标志 |
| `-flag <name>=<value>` | 设置JVM标志的值 |
| `-flags` | 显示所有JVM标志 |
| `-sysprops` | 显示所有系统属性 |
| `-h` | 显示帮助信息 |

## 💡 最佳实践

### 1. 基本使用
```bash
# 查看所有JVM标志
jinfo -flags <pid>

# 查看所有系统属性
jinfo -sysprops <pid>

# 查看特定JVM标志
jinfo -flag MaxHeapSize <pid>
```

### 2. 动态修改JVM参数
```bash
# 启用GC日志
jinfo -flag +PrintGCDetails <pid>

# 禁用GC日志
jinfo -flag -PrintGCDetails <pid>

# 修改堆大小（注意：某些参数不能动态修改）
jinfo -flag MaxHeapSize=2g <pid>
```

### 3. 保存配置信息
```bash
# 保存完整的JVM配置到文件
jinfo <pid> > jvm_config.txt

# 保存系统属性到文件
jinfo -sysprops <pid> > system_props.txt
```

## 📊 实际示例

### 示例1：查看JVM基本配置
```bash
# 获取进程ID
ps -ef | grep java

# 查看所有JVM标志
jinfo -flags 12345

# 输出示例：
# Attaching to process ID 12345, please wait...
# Debugger attached successfully.
# Server compiler detected.
# JVM version is 25.292-b10
# Non-default VM flags: -XX:CICompilerCount=4 -XX:InitialHeapSize=268435456 -XX:MaxHeapSize=4294967296 -XX:MinHeapSize=8388608 -XX:+UseCompressedClassPointers -XX:+UseCompressedOops -XX:+UseParallelGC
# Command line: -Xmx4g -Xms256m
```

### 示例2：查看系统属性
```bash
# 查看所有系统属性
jinfo -sysprops 12345

# 输出示例：
# Attaching to process ID 12345, please wait...
# Debugger attached successfully.
# Server compiler detected.
# JVM version is 25.292-b10
# java.runtime.name = Java(TM) SE Runtime Environment
# java.runtime.version = 1.8.0_292-b10
# java.home = /usr/lib/jvm/java-8-openjdk-amd64/jre
# java.vm.version = 25.292-b10
# java.vm.name = Java HotSpot(TM) 64-Bit Server VM
# java.vm.vendor = Oracle Corporation
# java.class.path = /path/to/application.jar
# java.library.path = /usr/java/packages/lib/amd64:/usr/lib/x86_64-linux-gnu/jni
# java.io.tmpdir = /tmp
# java.compiler = N/A
# java.ext.dirs = /usr/lib/jvm/java-8-openjdk-amd64/jre/lib/ext:/usr/java/packages/lib/ext
# sun.boot.library.path = /usr/lib/jvm/java-8-openjdk-amd64/jre/lib/amd64
# java.vm.specification.name = Java Virtual Machine Specification
# java.vm.specification.vendor = Oracle Corporation
# java.vm.specification.version = 1.8
# sun.cpu.endian = little
# sun.io.unicode.encoding = UnicodeLittle
# java.class.version = 52.0
```

### 示例3：动态调整JVM参数
```bash
# 启用详细GC日志
jinfo -flag +PrintGCDetails 12345

# 启用GC时间戳
jinfo -flag +PrintGCTimeStamps 12345

# 设置GC日志文件
jinfo -flag PrintGCDetails 12345

# 验证修改是否生效
jinfo -flag PrintGCDetails 12345
```

### 示例4：分析JVM配置差异
```bash
# 比较两个进程的JVM配置
jinfo -flags 12345 > config1.txt
jinfo -flags 67890 > config2.txt

# 使用diff比较差异
diff config1.txt config2.txt

# 或者使用grep查找特定配置
grep "MaxHeapSize" config1.txt config2.txt
```

## 🔍 常见使用场景

### 1. 性能调优
```bash
# 查看当前GC配置
jinfo -flag UseG1GC 12345
jinfo -flag G1HeapRegionSize 12345
jinfo -flag MaxGCPauseMillis 12345

# 动态调整GC参数
jinfo -flag MaxGCPauseMillis=200 12345
```

### 2. 故障排除
```bash
# 查看内存配置
jinfo -flag MaxHeapSize 12345
jinfo -flag InitialHeapSize 12345
jinfo -flag NewSize 12345

# 查看线程配置
jinfo -flag ThreadStackSize 12345
jinfo -flag MaxDirectMemorySize 12345
```

### 3. 应用配置验证
```bash
# 验证应用启动参数
jinfo -sysprops 12345 | grep "spring.profiles.active"
jinfo -sysprops 12345 | grep "server.port"
jinfo -sysprops 12345 | grep "logging.level"
```

## 🚀 高级技巧

### 1. 自动化配置检查脚本
```bash
#!/bin/bash
PID=$1
CONFIG_FILE="jvm_config_$(date +%Y%m%d_%H%M%S).txt"

echo "=== JVM配置检查报告 ===" > $CONFIG_FILE
echo "时间: $(date)" >> $CONFIG_FILE
echo "进程ID: $PID" >> $CONFIG_FILE
echo >> $CONFIG_FILE

echo "--- JVM标志 ---" >> $CONFIG_FILE
jinfo -flags $PID >> $CONFIG_FILE 2>&1

echo -e "\n--- 系统属性 ---" >> $CONFIG_FILE
jinfo -sysprops $PID >> $CONFIG_FILE 2>&1

echo "配置报告已生成: $CONFIG_FILE"
```

### 2. 配置参数监控脚本
```bash
#!/bin/bash
PID=$1
PARAM=$2
INTERVAL=${3:-60}

echo "监控JVM参数: $PARAM"
echo "进程ID: $PID"
echo "监控间隔: ${INTERVAL}秒"
echo

while true; do
    VALUE=$(jinfo -flag $PARAM $PID 2>/dev/null | grep "$PARAM" | awk '{print $2}')
    
    if [ ! -z "$VALUE" ]; then
        echo "$(date): $PARAM = $VALUE"
    else
        echo "$(date): 无法获取参数 $PARAM"
    fi
    
    sleep $INTERVAL
done
```

### 3. JVM配置对比工具
```bash
#!/bin/bash
PID1=$1
PID2=$2

echo "比较两个JVM进程的配置差异"
echo "进程1 (PID: $PID1):"
jinfo -flags $PID1 | head -5

echo -e "\n进程2 (PID: $PID2):"
jinfo -flags $PID2 | head -5

echo -e "\n=== 配置差异分析 ==="

# 获取所有标志
jinfo -flags $PID1 > config1.txt 2>/dev/null
jinfo -flags $PID2 > config2.txt 2>/dev/null

# 提取标志名称和值
grep "VM flags" config1.txt | sed 's/.*VM flags: //' | tr ' ' '\n' | sort > flags1.txt
grep "VM flags" config2.txt | sed 's/.*VM flags: //' | tr ' ' '\n' | sort > flags2.txt

echo "只在进程1中存在的标志:"
comm -23 flags1.txt flags2.txt

echo -e "\n只在进程2中存在的标志:"
comm -13 flags1.txt flags2.txt

echo -e "\n共同的标志:"
comm -12 flags1.txt flags2.txt

# 清理临时文件
rm -f config1.txt config2.txt flags1.txt flags2.txt
```

### 4. 配置优化建议脚本
```bash
#!/bin/bash
PID=$1

echo "=== JVM配置优化建议 ==="
echo "进程ID: $PID"
echo "时间: $(date)"
echo

# 检查堆内存配置
MAX_HEAP=$(jinfo -flag MaxHeapSize $PID 2>/dev/null | grep "MaxHeapSize" | awk '{print $2}')
INIT_HEAP=$(jinfo -flag InitialHeapSize $PID 2>/dev/null | grep "InitialHeapSize" | awk '{print $2}')

if [ ! -z "$MAX_HEAP" ] && [ ! -z "$INIT_HEAP" ]; then
    MAX_HEAP_MB=$((MAX_HEAP / 1024 / 1024))
    INIT_HEAP_MB=$((INIT_HEAP / 1024 / 1024))
    
    echo "堆内存配置:"
    echo "  最大堆大小: ${MAX_HEAP_MB} MB"
    echo "  初始堆大小: ${INIT_HEAP_MB} MB"
    
    if [ $INIT_HEAP_MB -lt $((MAX_HEAP_MB / 2)) ]; then
        echo "  建议: 初始堆大小可以设置为最大堆大小的50%"
    fi
fi

# 检查GC配置
GC_TYPE=$(jinfo -flags $PID 2>/dev/null | grep -o "Use[A-Za-z]*GC" | head -1)

echo -e "\n垃圾收集器: $GC_TYPE"

case $GC_TYPE in
    "UseG1GC")
        echo "  建议: G1GC适合大堆内存应用，建议设置MaxGCPauseMillis"
        ;;
    "UseParallelGC")
        echo "  建议: ParallelGC适合吞吐量优先的应用"
        ;;
    "UseConcMarkSweepGC")
        echo "  建议: CMS GC已废弃，建议迁移到G1GC"
        ;;
    *)
        echo "  建议: 检查GC配置是否合适"
        ;;
esac

# 检查其他重要参数
echo -e "\n其他重要配置:"
jinfo -flags $PID 2>/dev/null | grep -E "(ThreadStackSize|MaxDirectMemorySize|ReservedCodeCacheSize)" | while read line; do
    echo "  $line"
done
```

### 5. 实时配置监控面板
```bash
#!/bin/bash
PID=$1

echo "=== JVM配置监控面板 ==="
echo "进程ID: $PID"
echo "时间: $(date)"
echo

while true; do
    clear
    echo "=== JVM配置监控面板 ==="
    echo "进程ID: $PID"
    echo "时间: $(date)"
    echo
    
    echo "--- 关键JVM参数 ---"
    echo "MaxHeapSize: $(jinfo -flag MaxHeapSize $PID 2>/dev/null | grep "MaxHeapSize" | awk '{print $2}')"
    echo "UseG1GC: $(jinfo -flag UseG1GC $PID 2>/dev/null | grep "UseG1GC" | awk '{print $2}')"
    echo "PrintGCDetails: $(jinfo -flag PrintGCDetails $PID 2>/dev/null | grep "PrintGCDetails" | awk '{print $2}')"
    
    echo -e "\n--- 系统属性 ---"
    jinfo -sysprops $PID 2>/dev/null | grep -E "(java.version|spring.profiles.active|server.port)" | head -5
    
    echo -e "\n按 Ctrl+C 退出"
    sleep 5
done
```

## ⚠️ 注意事项

1. **权限要求**：需要与目标进程相同的用户权限
2. **参数限制**：并非所有JVM参数都可以动态修改
3. **性能影响**：频繁查询可能影响应用性能
4. **JVM版本**：不同JVM版本的参数和功能可能有差异
5. **生产环境**：在生产环境中谨慎修改JVM参数

## 📚 相关命令

- `jps` - 列出Java进程
- `jstack` - 生成线程转储
- `jmap` - 生成堆转储
- `jstat` - 查看JVM统计信息
- `java` - 启动JVM时设置参数

## 🔗 参考资料

- [Oracle JDK 官方文档](https://docs.oracle.com/en/java/javase/)
- [JVM 参数调优指南](https://docs.oracle.com/javase/8/docs/technotes/guides/vm/)
- [Java 性能调优最佳实践](https://docs.oracle.com/javase/8/docs/technotes/guides/troubleshoot/)
- [JVM 标志参数说明](https://docs.oracle.com/javase/8/docs/technotes/tools/unix/java.html)



