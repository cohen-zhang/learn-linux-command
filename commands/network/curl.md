# curl - 传输数据的工具

`curl` 是一个功能强大的命令行工具，用于在服务器之间传输数据，支持多种协议，是网络开发和测试的必备工具。

## 📖 语法

```bash
curl [选项] [URL...]
```

## 🔧 常用选项

| 选项 | 说明 |
|------|------|
| `-X 方法` | 指定HTTP请求方法 |
| `-H "头部"` | 添加HTTP头部 |
| `-d "数据"` | 发送POST数据 |
| `-F "字段=值"` | 发送表单数据 |
| `-u 用户:密码` | HTTP基本认证 |
| `-L` | 跟随重定向 |
| `-I` | 只显示响应头部 |
| `-o 文件` | 保存响应到文件 |
| `-s` | 静默模式 |
| `-v` | 详细输出 |
| `-k` | 允许不安全的SSL连接 |

## 💡 使用示例

### 1. 基本HTTP请求
```bash
curl https://httpbin.org/get
# 获取网页内容
```

### 2. 只显示响应头部
```bash
curl -I https://google.com
# 输出示例：
# HTTP/1.1 200 OK
# Content-Type: text/html
# Server: nginx
```

### 3. 保存文件
```bash
curl -o index.html https://example.com
# 或者使用 -O 保存原始文件名
curl -O https://example.com/file.pdf
```

### 4. POST请求
```bash
curl -X POST -d "name=john&age=30" https://httpbin.org/post
```

### 5. 发送JSON数据
```bash
curl -X POST -H "Content-Type: application/json" \
     -d '{"name":"john","age":30}' \
     https://httpbin.org/post
```

### 6. 基本认证
```bash
curl -u username:password https://api.example.com/protected
```

### 7. 上传文件
```bash
curl -F "file=@/path/to/file.txt" https://upload.example.com
```

### 8. 设置超时
```bash
curl --connect-timeout 10 --max-time 30 https://slow-server.com
```

### 9. API测试脚本
```bash
#!/bin/bash
# API测试脚本

API_URL="https://jsonplaceholder.typicode.com"

echo "=== API测试 ==="

# GET请求
echo "1. 获取用户列表:"
curl -s "$API_URL/users" | jq '.[0:2]' 2>/dev/null || curl -s "$API_URL/users" | head -5

# POST请求
echo -e "\n2. 创建新用户:"
curl -s -X POST -H "Content-Type: application/json" \
     -d '{"name":"John Doe","email":"john@example.com"}' \
     "$API_URL/users" | jq . 2>/dev/null

# PUT请求
echo -e "\n3. 更新用户:"
curl -s -X PUT -H "Content-Type: application/json" \
     -d '{"name":"Jane Doe"}' \
     "$API_URL/users/1" | jq . 2>/dev/null
```

### 10. 下载进度显示
```bash
curl -# -O https://example.com/large-file.zip
# # 显示简单进度条
```

## 🏆 最佳实践

### 1. REST API测试
```bash
# GET请求
curl -H "Authorization: Bearer $TOKEN" \
     "https://api.example.com/users?page=1&limit=10"

# POST创建资源
curl -X POST \
     -H "Content-Type: application/json" \
     -H "Authorization: Bearer $TOKEN" \
     -d '{"title":"New Post","body":"Content"}' \
     "https://api.example.com/posts"

# PUT更新资源
curl -X PUT \
     -H "Content-Type: application/json" \
     -d '{"status":"completed"}' \
     "https://api.example.com/tasks/123"

# DELETE删除资源
curl -X DELETE "https://api.example.com/posts/123"
```

### 2. 文件下载管理
```bash
# 断点续传
curl -C - -O https://example.com/large-file.iso

# 限速下载
curl --limit-rate 100k -O https://example.com/file.zip

# 同时下载多个文件
curl -O https://example.com/file1.txt \
     -O https://example.com/file2.txt
```

### 3. 网站监控
```bash
#!/bin/bash
# 网站可用性监控

URLS=("https://google.com" "https://github.com" "https://stackoverflow.com")
LOG_FILE="/var/log/website_monitor.log"

for url in "${URLS[@]}"; do
    response=$(curl -s -o /dev/null -w "%{http_code} %{time_total}" "$url")

    if [ $? -eq 0 ]; then
        echo "$(date): $url - $response" >> "$LOG_FILE"
    else
        echo "$(date): $url - 连接失败" >> "$LOG_FILE"
    fi
done
```

### 4. SSL证书检查
```bash
# 查看SSL证书信息
curl -v https://example.com 2>&1 | grep -A 10 "Server certificate"

# 检查证书过期时间
echo | openssl s_client -connect example.com:443 2>/dev/null | openssl x509 -noout -dates

# 忽略SSL证书错误（测试环境）
curl -k https://self-signed.example.com
```

### 5. 代理设置
```bash
# HTTP代理
curl -x http://proxy.example.com:8080 https://target.com

# SOCKS5代理
curl -x socks5://proxy.example.com:1080 https://target.com

# 认证代理
curl -x http://user:pass@proxy.example.com:8080 https://target.com
```

### 6. 性能测试
```bash
# 测试响应时间
curl -o /dev/null -s -w "Connect: %{time_connect}s\nTTFB: %{time_starttransfer}s\nTotal: %{time_total}s\n" \
     https://example.com

# 并发请求测试（需要安装ab或siege）
ab -n 100 -c 10 https://example.com/
```

### 7. 调试网络问题
```bash
# 详细调试输出
curl -v https://example.com

# 显示重定向过程
curl -L -v https://short.url/redirect

# 测试不同HTTP版本
curl --http1.1 https://example.com
curl --http2 https://example.com
```

### 8. 批量操作
```bash
# 从文件读取URL列表
curl -Z --parallel-max 5 --config urls.txt

# urls.txt 内容：
# url = "https://example.com/1"
# url = "https://example.com/2"
# output = "file1.html"
# url = "https://example.com/3"
# output = "file2.html"
```

## ⚠️ 注意事项

1. **SSL证书验证**：生产环境不要使用 `-k` 选项
2. **敏感信息**：不要在命令行中明文输入密码
3. **大文件下载**：注意磁盘空间和网络带宽
4. **API限制**：注意API的速率限制
5. **字符编码**：确保正确处理不同字符编码

## 🔗 相关命令

- `wget` - 文件下载工具
- `httpie` - 用户友好的HTTP客户端
- `jq` - JSON处理工具
- `openssl` - SSL/TLS工具
- `netcat` - 网络连接工具

## 📚 学习路径

1. 掌握基本用法：`curl URL`
2. 学习HTTP方法：`-X`, `-d`, `-F`
3. 理解响应处理：`-I`, `-o`, `-O`
4. 掌握认证和头部：`-H`, `-u`
5. 学习高级功能：代理、重定向、SSL

## 🎯 实际应用场景

- **API开发测试**：测试REST API接口
- **文件下载**：下载网络资源
- **网站监控**：检查网站可用性
- **网络调试**：分析HTTP请求和响应
- **自动化脚本**：集成到运维脚本中

## 🎯 如果只记这一条命令

**最核心用法**: `curl -I URL`
- **用途**: 获取HTTP响应头信息，快速检查网站状态
- **为什么**: 这是最实用的HTTP测试命令，可以检查网站是否可访问
- **示例**: 
  ```bash
  curl -I https://www.example.com
  # 获取网站响应头，检查HTTP状态码和服务器信息
  ```
