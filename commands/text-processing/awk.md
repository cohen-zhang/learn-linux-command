# awk - 文本处理工具

`awk` 是一个强大的文本处理和报告生成工具，可以进行复杂的文本分析和处理。

## 📖 语法

```bash
awk [选项] '程序' [文件...]
```

## 🔧 常用选项

| 选项 | 说明 |
|------|------|
| `-F` | 指定字段分隔符 |
| `-v` | 定义变量 |
| `-f` | 从文件中读取程序 |
| `-W` | 设置兼容性选项 |

## 🔧 内置变量

| 变量 | 说明 |
|------|------|
| `$0` | 整行内容 |
| `$1, $2, ...` | 第1、2...个字段 |
| `NF` | 字段数量 |
| `NR` | 当前行号 |
| `FNR` | 当前文件中的行号 |
| `FS` | 字段分隔符 |
| `OFS` | 输出字段分隔符 |
| `RS` | 记录分隔符 |
| `ORS` | 输出记录分隔符 |

## 💡 使用示例

### 1. 基本字段处理
```bash
# 显示第1个字段
awk '{print $1}' file.txt

# 显示第1和第3个字段
awk '{print $1, $3}' file.txt
```

### 2. 指定分隔符
```bash
# 以逗号为分隔符
awk -F, '{print $1, $2}' data.csv

# 以冒号为分隔符
awk -F: '{print $1}' /etc/passwd
```

### 3. 条件处理
```bash
# 只处理包含 "error" 的行
awk '/error/ {print $0}' logfile.txt

# 数值比较
awk '$3 > 100 {print $1, $3}' data.txt
```

### 4. BEGIN 和 END 块
```bash
# 添加表头和汇总
awk 'BEGIN {print "Name\tScore"}
     {total += $2; count++}
     {print $1 "\t" $2}
     END {print "Average:", total/count}' grades.txt
```

### 5. 字符串操作
```bash
# 字符串长度
awk '{print $1, length($1)}' file.txt

# 子字符串
awk '{print substr($1, 1, 3)}' file.txt

# 字符串替换
awk '{gsub(/old/, "new"); print}' file.txt
```

### 6. 数学运算
```bash
# 计算总和
awk '{sum += $1} END {print "Total:", sum}' numbers.txt

# 计算平均值
awk '{sum += $1; count++} END {print "Average:", sum/count}' data.txt

# 最大值和最小值
awk 'BEGIN {max=0; min=999999}
     {if($1>max) max=$1; if($1<min) min=$1}
     END {print "Max:", max, "Min:", min}' numbers.txt
```

### 7. 格式化输出
```bash
# 设置输出分隔符
awk 'BEGIN {OFS="\t"} {print $1, $2, $3}' data.txt

# 格式化数字
awk '{printf "%-10s %6.2f\n", $1, $2}' report.txt
```

### 8. 数组使用
```bash
# 统计单词出现次数
awk '{for(i=1;i<=NF;i++) words[$i]++}
     END {for(word in words) print word, words[word]}' text.txt

# 唯一值统计
awk '!seen[$1]++ {print $1}' data.txt
```

### 9. 多文件处理
```bash
# 处理多个文件
awk '{print FILENAME ":" NR ":" $0}' file1.txt file2.txt

# 文件间比较
awk 'FNR==NR {a[$1]=$2; next} {print $1, a[$1], $2}' file1.txt file2.txt
```

### 10. 复杂脚本
```bash
# 完整的 awk 脚本
awk '
BEGIN {
    print "=== Report ==="
    total = 0
}

NR > 1 && $3 > 50 {
    print "High score:", $1, $3
    total += $3
    count++
}

END {
    if (count > 0) {
        print "Average high score:", total/count
    }
    print "=== End ==="
}
' scores.csv
```

## 🏆 最佳实践

### 1. 日志分析
```bash
# 分析 Apache 日志
awk '{print $1}' access.log | sort | uniq -c | sort -nr | head -10

# 统计 HTTP 状态码
awk '{status[$9]++} END {for(s in status) print s, status[s]}' access.log

# 提取特定时间段的请求
awk '$4 ~ /15\/Dec\/2023:10/ {print $0}' access.log
```

### 2. 系统监控
```bash
# 分析进程内存使用
ps aux | awk 'NR>1 {mem[$11] += $6} END {for(proc in mem) print proc, mem[proc]"KB"}'

# 磁盘使用统计
df -h | awk 'NR>1 {print $1, $5}' | sort -k2 -hr

# 网络连接统计
netstat -tlnp | awk 'NR>2 {split($7,a,"/"); print a[2]}' | sort | uniq -c
```

### 3. 数据处理
```bash
# CSV 数据汇总
awk -F, 'NR>1 {sum[$1] += $3} END {for(item in sum) print item, sum[item]}' sales.csv

# 提取有效邮箱
awk '/^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$/ {print $0}' emails.txt

# 格式化表格数据
awk 'BEGIN {print "+-------+-------+"} {printf "| %-5s | %-5s |\n", $1, $2} END {print "+-------+-------+"}' data.txt
```

### 4. 配置文件解析
```bash
# 解析 INI 配置文件
awk -F= '/^\[.*\]$/ {section=$1} /^[^#=]*=/ {print section, $1, $2}' config.ini

# 提取 JSON 值（简单）
awk -F'"' '/"name":/ {print $4}' data.json
```

### 5. 代码分析
```bash
# 统计代码行数
find . -name "*.py" -exec awk 'END {print FILENAME, NR}' {} \;

# 查找空函数
awk '/^def / {func=$2} /^$/ {if(func) print func; func=""}' code.py

# 统计 import 语句
awk '/^import|^from/ {modules[$0]++} END {for(m in modules) print m}' *.py
```

### 6. 报表生成
```bash
# 生成销售报表
awk -F, '
BEGIN {
    print "=== Sales Report ==="
    print "Product\t\tSales\tRevenue"
    print "------------------------"
}
NR>1 {
    products[$1]++
    sales[$1] += $2
    revenue[$1] += $2 * $3
}
END {
    for(product in products) {
        printf "%-15s %6d %8.2f\n", product, sales[product], revenue[product]
    }
}
' sales.csv
```

### 7. 文本转换
```bash
# Markdown 转 HTML
awk '
/^#/ {
    level = length($1)
    $1 = ""
    printf "<h%d>%s</h%d>\n", level, $0, level
}
/^$/ {print "<p>"}
/^-/ {
    if (!in_list) {print "<ul>"; in_list=1}
    $1 = ""
    printf "<li>%s</li>\n", $0
}
/^[^-#]/ {
    if (in_list) {print "</ul>"; in_list=0}
    if (in_para) print $0
    else {print "<p>" $0; in_para=1}
}
' README.md
```

## ⚠️ 注意事项

1. **字段分隔符**：默认使用空格，需要时指定 `-F`
2. **变量作用域**：BEGIN 和 END 块中的变量是全局的
3. **数组索引**：awk 数组从1开始，但关联数组可以是字符串
4. **浮点运算**：awk 支持浮点运算，但整数运算更高效
5. **内存使用**：处理大文件时注意内存使用

## 🔗 相关命令

- `sed` - 流编辑器
- `grep` - 文本搜索工具
- `cut` - 截取文本字段
- `sort` - 排序工具
- `uniq` - 去除重复行

## 📚 学习路径

1. 掌握基本语法：字段处理和打印
2. 学习内置变量：NF, NR, FS 等
3. 理解 BEGIN/END 块
4. 掌握条件和循环
5. 学习数组和函数使用
6. 掌握复杂数据处理

## 🎯 实际应用场景

- **日志分析**：解析和分析系统日志
- **数据处理**：处理 CSV 和结构化数据
- **报表生成**：创建格式化的报告
- **系统监控**：分析系统状态和性能数据

## 🎯 如果只记这一条命令

**最核心用法**: `awk '{print $1}' filename`
- **用途**: 提取文件的第一个字段（列），常用于处理表格数据
- **为什么**: 这是最基础的awk用法，可以快速提取指定列的数据
- **示例**: 
  ```bash
  awk '{print $1}' /etc/passwd
  # 提取passwd文件的第一列（用户名）
  ```
