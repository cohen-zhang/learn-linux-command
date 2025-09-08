# nice - 运行程序并设置优先级

`nice` 命令用于以指定的优先级运行程序，而 `renice` 用于更改正在运行进程的优先级。

## 📖 语法

```bash
nice [选项] [优先级] 命令
renice [优先级] [选项] 标识符...
```

## 🔧 优先级说明

- **优先级范围**：-20（最高优先级）到 19（最低优先级）
- **普通用户**：只能设置正数优先级（降低优先级）
- **root用户**：可以设置任何优先级
- **默认优先级**：0

## 💡 使用示例

### 1. 以较低优先级运行程序
```bash
nice -n 10 ./backup_script.sh
# 或者
nice --10 ./backup_script.sh
```

### 2. 以较高优先级运行程序（需要root权限）
```bash
sudo nice -n -10 ./important_process
```

### 3. 查看当前进程优先级
```bash
ps -eo pid,ppid,ni,comm | head -10
# NI列显示nice值
```

### 4. 更改运行中进程的优先级
```bash
# 降低进程优先级
renice 10 1234

# 提高进程优先级（需要root权限）
sudo renice -10 1234
```

### 5. 批量更改进程优先级
```bash
# 更改所有apache进程的优先级
sudo renice -5 $(pgrep apache2)

# 更改特定用户的进程优先级
sudo renice 10 $(pgrep -u username)
```

### 6. 监控进程优先级
```bash
# 显示优先级最高的进程
ps -eo pid,ni,comm --sort=-ni | head -10

# 显示优先级最低的进程
ps -eo pid,ni,comm --sort=ni | head -10
```

### 7. 系统性能优化脚本
```bash
#!/bin/bash
# 系统性能优化脚本

echo "=== 进程优先级优化 ==="

# 降低非重要进程的优先级
renice 10 $(pgrep firefox) 2>/dev/null
renice 10 $(pgrep chrome) 2>/dev/null

# 提高重要服务的优先级
sudo renice -5 $(pgrep sshd) 2>/dev/null
sudo renice -5 $(pgrep nginx) 2>/dev/null

echo "优先级调整完成"
ps -eo pid,ppid,ni,comm | head -10
```

### 8. 备份脚本优化
```bash
#!/bin/bash
# 优化的备份脚本

echo "开始备份..."

# 以低优先级运行备份，避免影响系统性能
nice -n 19 rsync -av /source /backup

echo "备份完成"
```

### 9. 多任务负载均衡
```bash
# 运行CPU密集型任务
nice -n 15 ./cpu_intensive_task &

# 运行内存密集型任务
nice -n 10 ./memory_intensive_task &

# 运行I/O密集型任务
nice -n 5 ./io_intensive_task &

# 监控进程优先级
watch -n 1 "ps -eo pid,ppid,ni,comm,pcpu,pmem --sort=-pcpu | head -10"
```

### 10. 优先级继承
```bash
# 子进程继承父进程的优先级
nice -n 5 bash -c "echo 'Parent nice value: ' $(nice); ./child_script.sh"

# 在脚本中设置优先级
#!/bin/bash
# 设置脚本优先级
renice 10 $$
echo "脚本优先级已设置为: $(nice)"
```

## 🏆 最佳实践

### 1. 服务器负载管理
```bash
#!/bin/bash
# 服务器负载管理脚本

# 高优先级服务
HIGH_PRIORITY_PROCESSES=("sshd" "nginx" "mysql" "postgresql")
# 中优先级服务
MEDIUM_PRIORITY_PROCESSES=("cron" "syslog" "rsyslog")
# 低优先级任务
LOW_PRIORITY_PROCESSES=("backup" "logrotate" "updatedb")

# 设置高优先级
for process in "${HIGH_PRIORITY_PROCESSES[@]}"; do
    sudo renice -10 $(pgrep "$process") 2>/dev/null
done

# 设置中优先级
for process in "${MEDIUM_PRIORITY_PROCESSES[@]}"; do
    sudo renice -5 $(pgrep "$process") 2>/dev/null
done

# 设置低优先级
for process in "${LOW_PRIORITY_PROCESSES[@]}"; do
    sudo renice 10 $(pgrep "$process") 2>/dev/null
done

echo "进程优先级已优化"
```

### 2. 开发环境优化
```bash
# 编译时降低优先级
nice -n 15 make -j$(nproc)

# IDE和开发工具正常优先级
# 浏览器降低优先级
renice 10 $(pgrep chrome)

# 提高编译器优先级
sudo renice -5 $(pgrep gcc)
```

### 3. 实时监控脚本
```bash
#!/bin/bash
# 实时进程优先级监控

echo "实时进程优先级监控 (按Ctrl+C退出)"
echo "PID    NI    CPU%    MEM%    COMMAND"
echo "==================================="

while true; do
    # 清除屏幕
    clear

    # 显示时间
    echo "时间: $(date)"
    echo ""

    # 显示优先级异常的进程
    ps -eo pid,ni,pcpu,pmem,comm --sort=-pcpu | awk '
    BEGIN {print "PID\tNI\tCPU%\tMEM%\tCOMMAND"}
    NR>1 && $3 > 50 {print $1 "\t" $2 "\t" $3 "\t" $4 "\t" $5}
    ' | head -10

    echo ""
    echo "高CPU使用率进程 (>50%):"
    ps -eo pid,ni,pcpu,comm --sort=-pcpu | awk '$3 > 50 {print $1, $2, $3, $4}'

    sleep 5
done
```

### 4. 容器环境优化
```bash
# Docker容器优先级设置
docker run --rm --name high_priority_app \
    --cpuset-cpus 0-3 \
    myapp:latest

# 在容器内设置进程优先级
docker exec high_priority_app renice -10 1

# Kubernetes Pod优先级
kubectl create priorityclass high-priority \
    --value=1000000 \
    --global-default=false \
    --description="高优先级Pod"
```

### 5. 数据库优化
```bash
# 数据库服务高优先级
sudo renice -15 $(pgrep mysqld)
sudo renice -15 $(pgrep postgresql)

# 备份任务低优先级
nice -n 19 ./database_backup.sh

# 监控数据库性能
watch -n 5 "ps -eo pid,ppid,ni,pcpu,pmem,comm -C mysqld"
```

### 6. 安全考虑
```bash
# 安全进程高优先级
sudo renice -10 $(pgrep fail2ban)
sudo renice -10 $(pgrep ufw)

# 审计进程适当优先级
sudo renice -5 $(pgrep auditd)

# 防止恶意进程提高优先级
# 使用cgroups限制进程优先级
cgcreate -g cpu:/limited
cgset -r cpu.shares=512 limited
cgexec -g cpu:limited malicious_process
```

## ⚠️ 注意事项

1. **权限限制**：普通用户只能降低进程优先级
2. **系统影响**：过高的优先级可能影响系统响应
3. **优先级继承**：子进程继承父进程的优先级
4. **实时进程**：某些实时进程可能不受nice值影响
5. **资源竞争**：优先级不是唯一的性能影响因素

## 🔗 相关命令

- `chrt` - 设置进程调度策略
- `ionice` - 设置I/O优先级
- `taskset` - 设置CPU亲和性
- `ps` - 显示进程信息
- `top` - 实时进程监控

## 📚 学习路径

1. 理解优先级概念：nice值的含义和范围
2. 掌握nice命令：启动时设置优先级
3. 学习renice命令：运行时调整优先级
4. 掌握监控技巧：查看和分析优先级
5. 学习系统优化：合理分配进程优先级

## 🎯 实际应用场景

- **服务器优化**：平衡系统负载
- **多任务管理**：合理分配系统资源
- **性能调优**：优化关键进程性能
- **资源控制**：防止单个进程占用过多资源

## 🎯 如果只记这一条命令

**最核心用法**: `nice -n 10 command`
- **用途**: 以较低的优先级运行命令，减少对系统的影响
- **为什么**: 这是最实用的进程优先级控制命令，适合运行非关键任务
- **示例**: 
  ```bash
  nice -n 10 ./long_running_script.sh
  # 以较低优先级运行脚本，减少对系统性能的影响
  ```
