# Java 故障排除和性能监控命令指南

## 📖 概述

本目录包含了 Java 开发者和运维工程师最常用的故障排除和性能监控命令的详细文档。这些命令都是 JDK 自带的工具，无需额外安装，是 Java 应用性能调优和问题诊断的必备技能。

## 🛠️ 核心命令列表

### 1. 进程管理
- **[jps](jps.md)** - Java Process Status Tool
  - 列出所有 Java 进程
  - 显示进程ID、主类名和JVM参数
  - 故障排除的基础工具

### 2. 线程分析
- **[jstack](jstack.md)** - Java Stack Trace Tool
  - 生成线程转储信息
  - 诊断死锁、线程阻塞问题
  - 分析高CPU使用率

### 3. 内存分析
- **[jmap](jmap.md)** - Java Memory Map Tool
  - 生成堆转储文件
  - 分析内存使用情况
  - 检测内存泄漏

### 4. 性能监控
- **[jstat](jstat.md)** - Java Statistics Monitoring Tool
  - 实时监控JVM统计信息
  - 垃圾收集性能分析
  - 类加载和JIT编译统计

### 5. 配置管理
- **[jinfo](jinfo.md)** - Java Configuration Info Tool
  - 查看和修改JVM参数
  - 动态调整配置
  - 系统属性管理

## 🎯 使用场景

### 性能调优
- 内存使用优化
- 垃圾收集器调优
- JVM参数优化
- 线程池配置

### 故障排除
- 内存泄漏诊断
- 死锁检测
- 高CPU使用率分析
- 应用无响应问题

### 生产监控
- 实时性能监控
- 性能趋势分析
- 容量规划
- 性能报告生成

## 🚀 快速开始

### 1. 基本工作流程
```bash
# 1. 查找Java进程
jps -lv

# 2. 监控性能状态
jstat -gc <pid> 1000

# 3. 分析线程状态
jstack -l <pid> > thread_dump.txt

# 4. 分析内存使用
jmap -histo <pid> > memory_analysis.txt

# 5. 查看JVM配置
jinfo -flags <pid>
```

### 2. 常见问题诊断流程

#### 内存问题
```bash
# 1. 检查内存使用
jstat -gc <pid> 5000

# 2. 生成堆转储
jmap -dump:format=b,file=heap.hprof <pid>

# 3. 分析对象统计
jmap -histo:live <pid> > object_stats.txt
```

#### 线程问题
```bash
# 1. 生成线程转储
jstack -l <pid> > thread_dump.txt

# 2. 分析死锁
grep -A 20 "Found deadlock" thread_dump.txt

# 3. 查看线程状态
grep "java.lang.Thread.State" thread_dump.txt | sort | uniq -c
```

#### 性能问题
```bash
# 1. 监控GC性能
jstat -gcutil <pid> 1000

# 2. 查看JIT编译
jstat -compiler <pid>

# 3. 分析类加载
jstat -class <pid>
```

## 📊 监控脚本示例

### 自动化性能监控
```bash
#!/bin/bash
PID=$1
INTERVAL=${2:-5000}

echo "开始监控进程 $PID，间隔 ${INTERVAL}ms"

# 创建监控目录
MONITOR_DIR="monitor_$(date +%Y%m%d_%H%M%S)"
mkdir -p $MONITOR_DIR

# 启动各种监控
jstat -gc $PID $INTERVAL > $MONITOR_DIR/gc.log &
jstat -class $PID $INTERVAL > $MONITOR_DIR/class.log &
jstat -compiler $PID $INTERVAL > $MONITOR_DIR/compiler.log &

echo "监控已启动，日志保存在 $MONITOR_DIR"
echo "按 Ctrl+C 停止监控"
wait
```

### 性能报告生成
```bash
#!/bin/bash
PID=$1
REPORT_FILE="performance_report_$(date +%Y%m%d_%H%M%S).txt"

echo "生成性能报告..." > $REPORT_FILE

echo "=== 基本信息 ===" >> $REPORT_FILE
jps -lv | grep $PID >> $REPORT_FILE

echo -e "\n=== GC统计 ===" >> $REPORT_FILE
jstat -gc $PID >> $REPORT_FILE

echo -e "\n=== 线程转储 ===" >> $REPORT_FILE
jstack -l $PID >> $REPORT_FILE

echo -e "\n=== 内存统计 ===" >> $REPORT_FILE
jmap -histo $PID >> $REPORT_FILE

echo "报告已生成: $REPORT_FILE"
```

## ⚠️ 注意事项

### 生产环境使用
1. **性能影响**：某些命令可能影响应用性能
2. **磁盘空间**：堆转储文件可能很大
3. **权限要求**：需要适当的系统权限
4. **维护窗口**：建议在维护窗口期执行

### 最佳实践
1. **定期监控**：建立定期监控机制
2. **数据保存**：保存重要的诊断信息
3. **工具结合**：结合多种工具进行分析
4. **文档记录**：记录调优过程和结果

## 🔗 相关资源

### 官方文档
- [Oracle JDK 官方文档](https://docs.oracle.com/en/java/javase/)
- [JVM 调优指南](https://docs.oracle.com/javase/8/docs/technotes/guides/vm/)
- [Java 故障排除指南](https://docs.oracle.com/javase/8/docs/technotes/guides/troubleshoot/)

### 第三方工具
- **MAT (Memory Analyzer Tool)** - 堆转储分析
- **JProfiler** - 性能分析工具
- **VisualVM** - 可视化监控工具
- **Arthas** - 阿里巴巴开源的Java诊断工具

### 社区资源
- [Java Performance Tuning](https://www.javaperformancetuning.com/)
- [JVM 性能调优实践](https://github.com/rednaxelafx/jvm-serialization)
- [Java 性能优化最佳实践](https://github.com/rednaxelafx/jvm-serialization)

## 📚 学习路径

### 初级
1. 掌握 `jps` 和 `jinfo` 基本用法
2. 理解 JVM 内存模型和垃圾收集
3. 学会查看基本的性能指标

### 中级
1. 熟练使用 `jstat` 进行性能监控
2. 掌握 `jstack` 进行线程分析
3. 学会使用 `jmap` 进行内存分析

### 高级
1. 深入理解 JVM 调优原理
2. 掌握性能问题的诊断方法
3. 能够进行系统性的性能优化

## 🤝 贡献指南

欢迎提交 Issue 和 Pull Request 来改进这些文档：

1. 报告错误或遗漏
2. 添加新的使用示例
3. 改进文档结构
4. 翻译成其他语言

---

**注意**：这些命令都是 JDK 自带的工具，确保你的系统已正确安装 JDK 并配置了环境变量。



