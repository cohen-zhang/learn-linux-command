# netstat - 网络连接状态查看

`netstat` (Network Statistics) 命令用于显示网络连接、路由表、接口统计等网络相关信息，是网络故障排查和系统监控的重要工具。

## 📖 语法

```bash
netstat [选项]
```

## 🔧 常用选项

| 选项 | 说明 |
|------|------|
| `-t` | 显示TCP连接 |
| `-u` | 显示UDP连接 |
| `-n` | 以数字形式显示地址和端口 |
| `-l` | 只显示监听状态的连接 |
| `-p` | 显示进程ID和进程名 |
| `-a` | 显示所有连接 |
| `-r` | 显示路由表 |
| `-i` | 显示网络接口统计 |
| `-s` | 显示网络统计信息 |
| `-c` | 持续显示（每秒更新） |

## 💡 使用示例

### 1. 显示所有网络连接
```bash
netstat -a
# 输出示例：
# Active Internet connections (servers and established)
# Proto Recv-Q Send-Q Local Address           Foreign Address         State
# tcp        0      0 0.0.0.0:22              0.0.0.0:*               LISTEN
# tcp        0      0 127.0.0.1:25            0.0.0.0:*               LISTEN
# tcp        0      0 192.168.1.100:22        192.168.1.50:45678      ESTABLISHED
```

### 2. 显示TCP连接
```bash
netstat -t
# 只显示TCP连接
```

### 3. 显示监听端口
```bash
netstat -l
# 只显示监听状态的端口
```

### 4. 显示进程信息
```bash
netstat -p
# 显示进程ID和进程名
# 输出示例：
# tcp        0      0 0.0.0.0:22              0.0.0.0:*               LISTEN      1234/sshd
```

### 5. 数字形式显示
```bash
netstat -n
# 以数字形式显示IP地址和端口号，不进行域名解析
```

### 6. 组合选项使用
```bash
netstat -tuln
# 显示TCP和UDP监听端口，以数字形式显示
```

### 7. 显示路由表
```bash
netstat -r
# 输出示例：
# Kernel IP routing table
# Destination     Gateway         Genmask         Flags   MSS Window  irtt Iface
# default         192.168.1.1     0.0.0.0         UG        0 0          0 eth0
# 192.168.1.0     0.0.0.0         255.255.255.0   U         0 0          0 eth0
```

### 8. 显示网络接口统计
```bash
netstat -i
# 输出示例：
# Kernel Interface table
# Iface   MTU Met   RX-OK RX-ERR RX-DRP RX-OVR    TX-OK TX-ERR TX-DRP TX-OVR Flg
# eth0   1500 0     12345      0      0      0      6789      0      0      0 BMRU
# lo    65536 0       100      0      0      0       100      0      0      0 LRU
```

### 9. 显示网络统计信息
```bash
netstat -s
# 显示详细的网络协议统计信息
```

### 10. 实时监控网络连接
```bash
netstat -c
# 每秒更新显示网络连接状态
```

## ⚠️ 注意事项

1. **权限要求**：某些选项需要root权限才能显示完整信息
2. **性能影响**：在繁忙的系统上，netstat可能较慢
3. **现代替代品**：`ss` 命令是更现代和高效的替代方案
4. **输出格式**：不同系统可能有细微的输出格式差异
5. **进程信息**：`-p` 选项可能不显示所有进程信息

## 🔗 相关命令

- `ss` - 现代套接字统计工具
- `lsof` - 列出打开的文件和网络连接
- `nmap` - 网络扫描工具
- `tcpdump` - 网络包分析工具
- `iftop` - 网络流量监控工具
- `nethogs` - 按进程显示网络使用情况

## 📚 学习路径

1. 掌握基本用法：`netstat -a`
2. 理解连接状态：LISTEN, ESTABLISHED, TIME_WAIT等
3. 学习选项组合：`-tlnp`
4. 掌握路由和接口：`-r`, `-i`
5. 学习现代替代方案：`ss` 命令

## 🎯 实际应用场景

- **网络监控**：监控网络连接状态
- **故障排查**：诊断网络连接问题
- **安全审计**：检查可疑网络活动
- **服务管理**：查看服务端口占用情况
- **性能分析**：分析网络负载和连接分布

## 🎯 如果只记这一条命令

**最核心用法**: `netstat -tlnp`
- **用途**: 显示所有TCP监听端口，以数字形式显示，并显示进程信息
- **为什么**: 这是最实用的网络状态查看命令，可以快速了解系统监听的端口和对应的进程
- **示例**: 
  ```bash
  netstat -tlnp
  # 显示所有TCP监听端口，以数字形式显示IP和端口，并显示占用进程的PID和进程名
  ```
