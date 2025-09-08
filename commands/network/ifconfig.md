# ifconfig - 配置网络接口

`ifconfig` (Interface Configuration) 命令用于配置和显示网络接口信息，是网络配置的基础工具。

## 📖 语法

```bash
ifconfig [接口] [选项]
```

## 🔧 常用选项

| 选项 | 说明 |
|------|------|
| `up` | 启用网络接口 |
| `down` | 禁用网络接口 |
| `inet addr` | 设置IPv4地址 |
| `netmask` | 设置子网掩码 |
| `broadcast` | 设置广播地址 |
| `mtu` | 设置最大传输单元 |
| `hw ether` | 设置MAC地址 |

## 💡 使用示例

### 1. 显示所有网络接口信息
```bash
ifconfig
# 输出示例：
# eth0: flags=4163<UP,BROADCAST,RUNNING,MULTICAST>  mtu 1500
#       inet 192.168.1.100  netmask 255.255.255.0  broadcast 192.168.1.255
#       inet6 fe80::a00:27ff:fe4e:66a1  prefixlen 64  scopeid 0x20<link>
#       ether 08:00:27:4e:66:a1  txqueuelen 1000  (Ethernet)
#       RX packets 12345  bytes 9876543 (9.8 MB)
#       RX errors 0  dropped 0  overruns 0  frame 0
#       TX packets 6789  bytes 1234567 (1.2 MB)
#       TX errors 0  dropped 0 overruns 0  carrier 0  collisions 0
```

### 2. 显示特定接口信息
```bash
ifconfig eth0
# 或者
ifconfig enp0s3
```

### 3. 配置IP地址
```bash
# 设置临时IP地址（需要root权限）
sudo ifconfig eth0 192.168.1.200 netmask 255.255.255.0

# 添加辅助IP地址
sudo ifconfig eth0:1 192.168.1.201 netmask 255.255.255.0
```

### 4. 启用/禁用网络接口
```bash
# 禁用接口
sudo ifconfig eth0 down

# 启用接口
sudo ifconfig eth0 up
```

### 5. 配置网络参数
```bash
# 设置MTU
sudo ifconfig eth0 mtu 9000

# 设置广播地址
sudo ifconfig eth0 broadcast 192.168.1.255

# 设置MAC地址（需要先down接口）
sudo ifconfig eth0 down
sudo ifconfig eth0 hw ether 00:11:22:33:44:55
sudo ifconfig eth0 up
```

### 6. 网络故障排查
```bash
#!/bin/bash
# 网络诊断脚本

echo "=== 网络接口状态 ==="
ifconfig | grep -A 1 "^[a-zA-Z]"

echo ""
echo "=== 路由表 ==="
route -n

echo ""
echo "=== DNS配置 ==="
cat /etc/resolv.conf

echo ""
echo "=== 网络连接测试 ==="
ping -c 3 8.8.8.8
```

### 7. 监控网络流量
```bash
# 显示网络统计信息
ifconfig eth0 | grep -E "(RX|TX) packets"

# 实时监控（每秒更新）
watch -n 1 "ifconfig eth0 | grep -E '(RX|TX) packets'"
```

### 8. 重置网络配置
```bash
#!/bin/bash
# 重置网络配置脚本

INTERFACE="eth0"

# 禁用接口
sudo ifconfig $INTERFACE down

# 启用接口
sudo ifconfig $INTERFACE up

# DHCP获取IP（如果使用NetworkManager）
sudo dhclient $INTERFACE

echo "网络接口 $INTERFACE 已重置"
```

### 9. 查看IPv6配置
```bash
ifconfig | grep -A 2 "inet6"
```

### 10. 网络性能测试
```bash
# 查看丢包率和错误统计
ifconfig eth0 | grep -E "(errors|dropped|overruns)"

# 重置统计信息
sudo ifconfig eth0 down && sudo ifconfig eth0 up
```

## 🏆 最佳实践

### 1. 网络配置脚本
```bash
#!/bin/bash
# 静态IP配置脚本

INTERFACE="eth0"
IP_ADDR="192.168.1.100"
NETMASK="255.255.255.0"
GATEWAY="192.168.1.1"
DNS="8.8.8.8"

# 配置IP地址
sudo ifconfig $INTERFACE $IP_ADDR netmask $NETMASK up

# 配置默认路由
sudo route add default gw $GATEWAY

# 配置DNS
echo "nameserver $DNS" | sudo tee /etc/resolv.conf

echo "网络配置完成"
```

### 2. 网络监控
```bash
# 监控网络接口状态
#!/bin/bash
INTERFACE="eth0"

while true; do
    RX_BYTES=$(ifconfig $INTERFACE | grep "RX bytes" | awk '{print $3}' | cut -d: -f2)
    TX_BYTES=$(ifconfig $INTERFACE | grep "TX bytes" | awk '{print $7}' | cut -d: -f2)

    echo "$(date): RX: $RX_BYTES bytes, TX: $TX_BYTES bytes"
    sleep 60
done
```

### 3. 多接口管理
```bash
# 显示所有活动接口
ifconfig | grep -E "^[a-zA-Z].*:" | grep -v "lo:" | cut -d: -f1

# 检查接口状态
for iface in $(ifconfig | grep -E "^[a-zA-Z].*:" | cut -d: -f1); do
    status=$(ifconfig $iface | grep -o "UP\|DOWN")
    echo "$iface: $status"
done
```

### 4. 安全配置
```bash
# 禁用不需要的接口
sudo ifconfig wlan0 down

# 防止IP欺骗
sudo ifconfig eth0 -arp  # 禁用ARP（需要小心）

# 查看MAC地址过滤
arp -a
```

### 5. 虚拟接口配置
```bash
# 创建虚拟接口
sudo ifconfig eth0:0 192.168.1.101 netmask 255.255.255.0

# 配置别名接口
sudo ifconfig eth0:backup 192.168.1.102 netmask 255.255.255.0

# 查看所有别名
ifconfig | grep -E "^eth0"
```

### 6. 网络负载均衡
```bash
# 多个IP地址配置（负载均衡）
sudo ifconfig eth0:1 192.168.1.201 netmask 255.255.255.0
sudo ifconfig eth0:2 192.168.1.202 netmask 255.255.255.0

# 检查路由分布
ip route show
```

## ⚠️ 注意事项

1. **权限要求**：网络配置需要root权限
2. **配置持久性**：ifconfig配置在重启后会丢失
3. **现代替代品**：在现代Linux中，ip命令是更好的选择
4. **接口命名**：不同系统可能使用不同的接口命名方案
5. **MAC地址修改**：修改MAC地址可能违反网络政策

## 🔗 相关命令

- `ip` - 现代网络配置工具
- `route` - 显示/修改路由表
- `arp` - ARP缓存管理
- `netstat` - 网络连接状态
- `ss` - 套接字统计

## 📚 学习路径

1. 掌握基本用法：`ifconfig`
2. 理解输出信息：IP地址、MAC地址、统计信息
3. 学习接口控制：`up`, `down`
4. 掌握地址配置：IP、子网掩码、广播
5. 理解现代替代方案

## 🎯 实际应用场景

- **网络配置**：手动配置网络接口
- **故障排查**：检查网络接口状态
- **性能监控**：监控网络流量统计
- **系统维护**：临时网络配置修改

## 🎯 如果只记这一条命令

**最核心用法**: `ifconfig`
- **用途**: 显示所有网络接口的配置信息
- **为什么**: 这是最基础的网络配置查看命令，快速了解网络状态
- **示例**: 
  ```bash
  ifconfig
  # 显示所有网络接口的IP地址、MAC地址、状态等信息
  ```
