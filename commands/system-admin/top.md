# top - 实时显示系统进程信息

`top` 命令提供了一个动态的实时视图，显示系统中进程的资源使用情况，是系统管理员最重要的监控工具之一。

## 📖 语法

```bash
top [选项]
```

## 🔧 常用选项

| 选项 | 说明 |
|------|------|
| `-d 秒数` | 设置刷新间隔 |
| `-p PID` | 只监控指定进程 |
| `-u 用户名` | 只显示指定用户的进程 |
| `-n 次数` | 显示次数后退出 |
| `-b` | 批处理模式（用于脚本） |
| `-i` | 不显示空闲进程 |

## 💡 使用示例

### 1. 基本使用
```bash
top
# 显示实时系统状态和进程列表
```

### 2. 设置刷新间隔
```bash
top -d 2
# 每2秒刷新一次
```

### 3. 监控特定进程
```bash
top -p 1234
# 只监控PID为1234的进程
```

### 4. 监控多个进程
```bash
top -p 1234,5678,9012
```

### 5. 只显示指定用户的进程
```bash
top -u username
```

### 6. 批处理模式（用于脚本）
```bash
top -b -n 1
# 运行一次后退出，用于脚本中获取快照
```

### 7. 不显示空闲进程
```bash
top -i
```

## 🔧 交互式命令

在 top 运行时，可以使用以下交互命令：

| 命令 | 说明 |
|------|------|
| `h` | 显示帮助 |
| `q` | 退出 |
| `k` | 杀死进程 |
| `r` | 重新设置进程优先级 |
| `s` | 设置刷新间隔 |
| `f` | 设置显示字段 |
| `o` | 设置排序字段 |
| `u` | 显示指定用户的进程 |
| `1` | 切换CPU显示模式 |

### 排序命令
| 命令 | 说明 |
|------|------|
| `M` | 按内存使用率排序 |
| `P` | 按CPU使用率排序 |
| `T` | 按运行时间排序 |
| `N` | 按PID排序 |

## 💡 高级使用示例

### 1. 脚本中获取系统信息
```bash
#!/bin/bash
# 获取系统负载信息
top -b -n 1 | head -5

# 获取内存使用最多的进程
top -b -n 1 -o %MEM | head -10

# 获取CPU使用最多的进程
top -b -n 1 -o %CPU | head -10
```

### 2. 监控特定应用
```bash
# 监控Apache进程
top -p $(pgrep apache2 | tr '\n' ',' | sed 's/,$//')

# 监控MySQL进程
top -p $(pgrep mysql | tr '\n' ',' | sed 's/,$//')
```

### 3. 自动化监控脚本
```bash
#!/bin/bash
LOG_FILE="/var/log/system_monitor.log"
THRESHOLD=80

while true; do
    # 获取CPU使用率最高的进程
    CPU_PROCESS=$(top -b -n 1 -o %CPU | sed -n '8p')

    # 获取内存使用率最高的进程
    MEM_PROCESS=$(top -b -n 1 -o %MEM | sed -n '8p')

    echo "$(date): $CPU_PROCESS | $MEM_PROCESS" >> "$LOG_FILE"

    # 检查是否超过阈值
    CPU_USAGE=$(echo "$CPU_PROCESS" | awk '{print $9}')
    if (( $(echo "$CPU_USAGE > $THRESHOLD" | bc -l) )); then
        echo "WARNING: High CPU usage detected!" | mail -s "System Alert" admin@example.com
    fi

    sleep 300  # 5分钟检查一次
done
```

### 4. 比较系统性能
```bash
# 保存当前状态
top -b -n 1 > before.txt

# 运行负载测试
stress --cpu 4 --timeout 60

# 保存测试后状态
top -b -n 1 > after.txt

# 比较结果
diff before.txt after.txt
```

## 🏆 最佳实践

### 1. 日常系统监控
```bash
# 快速查看系统状态
top -d 1

# 监控特定服务
top -p $(pgrep nginx | head -5 | tr '\n' ',' | sed 's/,$//')
```

### 2. 故障排查
```bash
# 查看内存泄漏
top -o %MEM

# 查找CPU消耗者
top -o %CPU

# 监控僵尸进程
top -i  # 隐藏空闲进程，更容易看到活跃进程
```

### 3. 性能基准测试
```bash
# 记录性能数据
top -b -d 1 -n 60 > performance_$(date +%Y%m%d_%H%M).log

# 分析日志数据
awk '/^top -/ {getline; print}' performance.log | sort -k9 -nr | head -10
```

### 4. 资源限制监控
```bash
# 监控用户资源使用
top -u username

# 查看进程优先级
top -p 1234  # 然后按 'f' 添加PR列（优先级）
```

### 5. 网络服务监控
```bash
# 监控网络服务进程
PROCESS_LIST=$(pgrep -f "nginx\|apache\|mysql\|postgresql")
if [ -n "$PROCESS_LIST" ]; then
    top -p $(echo $PROCESS_LIST | tr ' ' ',')
fi
```

## ⚠️ 注意事项

1. **资源消耗**：top 本身会消耗系统资源
2. **权限问题**：查看其他用户的进程需要相应权限
3. **刷新频率**：过高的刷新频率会影响系统性能
4. **历史记录**：top 不保存历史数据，需要结合其他工具
5. **颜色显示**：在某些终端中可能不支持颜色显示

## 🔗 相关命令

- `htop` - 增强版的top，提供更友好的界面
- `ps` - 静态进程状态查看
- `vmstat` - 虚拟内存统计
- `iostat` - IO统计
- `sar` - 系统活动报告

## 📚 学习路径

1. 掌握基本用法：`top`
2. 理解显示信息：负载、内存、进程状态
3. 学习交互命令：排序、过滤、杀死进程
4. 掌握脚本集成：批处理模式
5. 学习高级监控技巧

## 🎯 实际应用场景

- **实时监控**：观察系统性能和进程状态
- **故障诊断**：定位性能瓶颈和高消耗进程
- **容量规划**：分析系统资源使用趋势
- **自动化运维**：脚本化监控和告警

## 常用场景

### 1. 实时监控系统性能
- **描述**: 使用 `top` 命令可以实时查看系统的整体性能，包括CPU、内存使用情况。
- **命令**: `top`
- **应用**: 适用于需要持续监控系统资源的场合。

### 2. 排查高负载进程
- **描述**: 通过 `top` 可以识别出占用CPU或内存较多的进程。
- **命令**: `top`，然后按 `P` 或 `M` 键排序。
- **应用**: 适用于需要优化系统性能或排查问题的场合。

### 3. 监控特定用户的进程
- **描述**: 可以通过 `top` 监控特定用户的进程。
- **命令**: `top -u username`
- **应用**: 适用于需要监控特定用户活动的场合。

## 📊 top 命令输出结果示例

### 基本输出示例

```bash
top - 15:32:01 up  1:23,  2 users,  load average: 0.00, 0.01, 0.05
Tasks: 123 total,   1 running, 122 sleeping,   0 stopped,   0 zombie
%Cpu(s):  0.3 us,  0.2 sy,  0.0 ni, 99.5 id,  0.0 wa,  0.0 hi,  0.0 si,  0.0 st
MiB Mem :  8000.0 total,  2000.0 free,  4000.0 used,  2000.0 buff/cache
MiB Swap:  2000.0 total,  2000.0 free,     0.0 used.  3500.0 avail Mem

  PID USER      PR  NI    VIRT    RES    SHR S  %CPU  %MEM     TIME+ COMMAND
  1234 user     20   0  123456  12345   1234 S   0.3   0.1   0:01.23 example-process
  5678 admin    20   0  234567  23456   2345 S   0.2   0.2   0:02.34 system-service
  9012 guest    20   0   45678   4567    456 S   0.1   0.1   0:00.45 user-app
```

### 输出结果详细说明

#### 1. 系统信息行
```
top - 15:32:01 up  1:23,  2 users,  load average: 0.00, 0.01, 0.05
```
- **15:32:01**: 当前系统时间
- **up 1:23**: 系统运行时间（1小时23分钟）
- **2 users**: 当前登录用户数
- **load average**: 系统负载平均值
  - 第一个值（0.00）: 1分钟平均负载
  - 第二个值（0.01）: 5分钟平均负载
  - 第三个值（0.05）: 15分钟平均负载

#### 2. 任务统计行
```
Tasks: 123 total,   1 running, 122 sleeping,   0 stopped,   0 zombie
```
- **123 total**: 总任务数
- **1 running**: 正在运行的任务数
- **122 sleeping**: 睡眠状态的任务数
- **0 stopped**: 停止状态的任务数
- **0 zombie**: 僵尸进程数

#### 3. CPU使用率行
```
%Cpu(s):  0.3 us,  0.2 sy,  0.0 ni, 99.5 id,  0.0 wa,  0.0 hi,  0.0 si,  0.0 st
```
- **0.3 us**: 用户空间CPU使用率（0.3%）
- **0.2 sy**: 系统空间CPU使用率（0.2%）
- **0.0 ni**: 用户进程优先级调整后的CPU使用率（0.0%）
- **99.5 id**: 空闲CPU时间（99.5%）
- **0.0 wa**: 等待I/O的CPU时间（0.0%）
- **0.0 hi**: 硬件中断CPU时间（0.0%）
- **0.0 si**: 软件中断CPU时间（0.0%）
- **0.0 st**: 被其他虚拟机占用的CPU时间（0.0%）

#### 4. 内存使用行
```
MiB Mem :  8000.0 total,  2000.0 free,  4000.0 used,  2000.0 buff/cache
```
- **8000.0 total**: 总物理内存（8GB）
- **2000.0 free**: 空闲内存（2GB）
- **4000.0 used**: 已使用内存（4GB）
- **2000.0 buff/cache**: 缓冲区/缓存内存（2GB）

#### 5. 交换分区行
```
MiB Swap:  2000.0 total,  2000.0 free,     0.0 used.  3500.0 avail Mem
```
- **2000.0 total**: 总交换分区大小（2GB）
- **2000.0 free**: 空闲交换分区（2GB）
- **0.0 used**: 已使用交换分区（0GB）
- **3500.0 avail Mem**: 可用内存（3.5GB，包括可回收的缓存）

#### 6. 进程列表表头
```
  PID USER      PR  NI    VIRT    RES    SHR S  %CPU  %MEM     TIME+ COMMAND
```
- **PID**: 进程ID
- **USER**: 进程所有者用户名
- **PR**: 进程优先级
- **NI**: 进程nice值
- **VIRT**: 虚拟内存使用量
- **RES**: 物理内存使用量
- **SHR**: 共享内存使用量
- **S**: 进程状态
- **%CPU**: CPU使用率百分比
- **%MEM**: 内存使用率百分比
- **TIME+**: 进程运行时间
- **COMMAND**: 命令名称

#### 7. 进程状态说明
- **R**: 运行中（Running）
- **S**: 睡眠中（Sleeping）
- **D**: 不可中断睡眠（Uninterruptible sleep）
- **Z**: 僵尸进程（Zombie）
- **T**: 停止或被追踪（Stopped or Traced）

### 实际应用示例

#### 高负载系统示例
```bash
top - 16:45:23 up  2:15,  5 users,  load average: 2.45, 1.89, 1.23
Tasks: 156 total,   8 running, 148 sleeping,   0 stopped,   0 zombie
%Cpu(s): 45.2 us, 12.3 sy,  0.0 ni, 42.5 id,  0.0 wa,  0.0 hi,  0.0 si,  0.0 st
MiB Mem :  8000.0 total,   500.0 free,  6500.0 used,  1000.0 buff/cache
MiB Swap:  2000.0 total,   100.0 free,  1900.0 used.   800.0 avail Mem

  PID USER      PR  NI    VIRT    RES    SHR S  %CPU  %MEM     TIME+ COMMAND
  1234 webuser  20   0  512345  123456  12345 R  25.3   1.5   2:34.56 web-server
  5678 dbuser   20   0  234567   89012   8901 S  18.7   1.1   1:23.45 database
  9012 appuser  20   0  345678   67890   6789 S  12.4   0.8   0:56.78 app-process
```

**分析说明**：
- 系统负载较高（2.45），表明系统繁忙
- CPU使用率较高（用户空间45.2% + 系统空间12.3%）
- 内存使用率较高（6500MB/8000MB）
- 交换分区使用较多（1900MB/2000MB）
- web-server进程占用CPU最多（25.3%）

#### 正常系统示例
```bash
top - 10:15:45 up  5:30,  2 users,  load average: 0.12, 0.08, 0.05
Tasks: 98 total,   1 running,  97 sleeping,   0 stopped,   0 zombie
%Cpu(s):  2.1 us,  1.2 sy,  0.0 ni, 96.7 id,  0.0 wa,  0.0 hi,  0.0 si,  0.0 st
MiB Mem :  8000.0 total,  3500.0 free,  3000.0 used,  1500.0 buff/cache
MiB Swap:  2000.0 total,  2000.0 free,     0.0 used.  5000.0 avail Mem

  PID USER      PR  NI    VIRT    RES    SHR S  %CPU  %MEM     TIME+ COMMAND
  1234 system   20   0   12345    1234    123 S   1.2   0.0   0:12.34 systemd
  5678 user     20   0   23456    2345    234 S   0.8   0.0   0:05.67 user-app
```

**分析说明**：
- 系统负载正常（0.12），表明系统空闲
- CPU使用率较低（用户空间2.1% + 系统空间1.2%）
- 内存使用正常，有充足的可用内存
- 交换分区未使用，系统运行良好
