# chmod - 更改文件权限

`chmod` (Change Mode) 命令用于更改文件和目录的权限，是Linux权限管理的基础工具。

## 📖 语法

```bash
chmod [选项] 权限 文件...
```

## 🔧 权限表示方法

### 1. 数字表示法（八进制）
| 权限 | 二进制 | 八进制 | 说明 |
|------|--------|--------|------|
| --- | 000 | 0 | 无权限 |
| --x | 001 | 1 | 执行 |
| -w- | 010 | 2 | 写 |
| -wx | 011 | 3 | 写+执行 |
| r-- | 100 | 4 | 读 |
| r-x | 101 | 5 | 读+执行 |
| rw- | 110 | 6 | 读+写 |
| rwx | 111 | 7 | 读+写+执行 |

### 2. 符号表示法
- `u` - 用户（文件所有者）
- `g` - 组（文件所属组）
- `o` - 其他用户
- `a` - 所有用户（ugo）
- `+` - 添加权限
- `-` - 移除权限
- `=` - 设置权限

## 💡 使用示例

### 1. 数字表示法
```bash
# 设置文件为rw-r--r--
chmod 644 file.txt

# 设置目录为rwxr-xr-x
chmod 755 directory/

# 设置脚本为可执行
chmod 755 script.sh

# 设置私有文件
chmod 600 private.txt
```

### 2. 符号表示法
```bash
# 给所有者添加执行权限
chmod u+x script.sh

# 移除组的写权限
chmod g-w file.txt

# 给其他用户添加读权限
chmod o+r file.txt

# 设置所有权限
chmod a=rwx file.txt
```

### 3. 递归设置权限
```bash
# 递归设置目录及内容权限
chmod -R 755 /home/user/scripts/

# 只设置目录权限，文件保持不变
find /path/to/dir -type d -exec chmod 755 {} \;

# 只设置文件权限，目录保持不变
find /path/to/dir -type f -exec chmod 644 {} \;
```

### 4. 特殊权限
```bash
# 设置SUID位（需要root权限）
chmod u+s /usr/bin/passwd

# 设置SGID位
chmod g+s /usr/bin/wall

# 设置粘滞位（防止删除其他用户的文件）
chmod +t /tmp

# 查看特殊权限
ls -l /usr/bin/passwd  # 看到s权限
ls -ld /tmp           # 看到t权限
```

### 5. 批量修改权限
```bash
# 修改所有.sh文件的权限
chmod +x *.sh

# 修改所有.txt文件的权限
chmod 644 *.txt

# 使用find批量修改
find . -name "*.sh" -exec chmod +x {} \;

# 修改目录下所有文件的权限
chmod -R 644 directory/
chmod -R a+X directory/  # 保持目录的执行权限
```

### 6. 权限修复脚本
```bash
#!/bin/bash
# 权限修复脚本

echo "=== 权限修复工具 ==="

# 修复脚本文件权限
find /home/user/scripts -name "*.sh" -exec chmod +x {} \;
echo "脚本文件权限已修复"

# 修复配置文件权限
find /etc -name "*.conf" -exec chmod 644 {} \;
echo "配置文件权限已修复"

# 修复目录权限
find /home/user -type d -exec chmod 755 {} \;
echo "目录权限已修复"

# 修复私有文件权限
chmod 600 ~/.ssh/id_rsa
chmod 644 ~/.ssh/id_rsa.pub
echo "SSH密钥权限已修复"
```

### 7. 安全权限设置
```bash
# 设置Web服务器文件权限
chmod 644 /var/www/html/*.html
chmod 755 /var/www/html/*.php

# 设置数据库文件权限
chmod 600 /var/lib/mysql/mysql.sock

# 设置日志文件权限
chmod 640 /var/log/*.log
```

### 8. 查看权限详细信息
```bash
# 查看文件权限的数字表示
stat -c "%a %n" file.txt

# 查看目录及其内容的权限
ls -laR directory/ | head -20

# 查找权限异常的文件
find /home/user -type f -perm 777
find /home/user -type f -perm /111  # 可执行文件
```

### 9. 权限审计
```bash
#!/bin/bash
# 权限审计脚本

echo "=== 权限审计报告 ==="
echo "生成时间: $(date)"
echo ""

echo "1. 具有写权限的系统文件:"
find /bin /sbin /usr/bin -type f -perm /222 2>/dev/null

echo ""
echo "2. 世界可写的文件:"
find /home -type f -perm -002 2>/dev/null | head -10

echo ""
echo "3. 没有所有者的文件:"
find / -nouser -o -nogroup 2>/dev/null | head -10

echo ""
echo "4. SUID/SGID文件:"
find / -type f \( -perm -4000 -o -perm -2000 \) 2>/dev/null | head -10
```

### 10. 权限模板
```bash
# 创建权限模板
set_permissions() {
    local file=$1
    local type=$2

    case $type in
        "script")
            chmod 755 "$file"
            ;;
        "config")
            chmod 644 "$file"
            ;;
        "private")
            chmod 600 "$file"
            ;;
        "public")
            chmod 644 "$file"
            ;;
        *)
            echo "未知类型: $type"
            ;;
    esac
}

# 使用示例
set_permissions myscript.sh script
set_permissions config.ini config
set_permissions secret.txt private
```

## 🏆 最佳实践

### 1. 权限安全原则
```bash
# 最小权限原则
chmod 644 public.txt    # 公开文件
chmod 600 private.txt   # 私有文件
chmod 755 script.sh     # 可执行脚本
chmod 700 private_dir/  # 私有目录

# 避免危险权限
# 不要使用这些权限
chmod 777 file.txt      # 过于宽松
chmod +s script.sh      # SUID可能有安全风险
```

### 2. Web服务器权限配置
```bash
#!/bin/bash
# Web服务器权限配置

WEB_ROOT="/var/www/html"
USER="www-data"
GROUP="www-data"

# 设置目录权限
find "$WEB_ROOT" -type d -exec chmod 755 {} \;
find "$WEB_ROOT" -type d -exec chown "$USER:$GROUP" {} \;

# 设置文件权限
find "$WEB_ROOT" -type f -exec chmod 644 {} \;
find "$WEB_ROOT" -type f -exec chown "$USER:$GROUP" {} \;

# 设置特殊权限（如果需要）
chmod 640 "$WEB_ROOT/config.php"
```

### 3. 开发环境权限管理
```bash
# 项目目录权限
chmod -R 755 project_dir/
chmod -R g+w project_dir/  # 组可写
find project_dir -name "*.sh" -exec chmod +x {} \;

# Git仓库权限
chmod -R 755 .git/
chmod 644 .git/config
chmod 600 .git/config.local  # 如果有本地配置
```

### 4. 系统维护权限检查
```bash
# 检查关键系统文件权限
check_system_permissions() {
    echo "检查关键系统文件权限..."

    # 检查passwd文件
    if [ "$(stat -c %a /etc/passwd)" != "644" ]; then
        echo "警告: /etc/passwd 权限异常"
    fi

    # 检查shadow文件
    if [ "$(stat -c %a /etc/shadow)" != "600" ]; then
        echo "警告: /etc/shadow 权限异常"
    fi

    # 检查sudoers文件
    if [ "$(stat -c %a /etc/sudoers)" != "440" ]; then
        echo "警告: /etc/sudoers 权限异常"
    fi
}

check_system_permissions
```

### 5. 权限继承设置
```bash
# 设置目录默认权限
chmod 755 /home/user
umask 022  # 新建文件默认644，新建目录默认755

# 设置组权限继承
chmod g+s directory/  # SGID位，新建文件继承目录组
```

### 6. 备份和恢复权限
```bash
# 备份文件权限
getfacl -R /important/dir > permissions_backup.txt

# 恢复文件权限
setfacl --restore=permissions_backup.txt

# 或者使用tar保留权限
tar -cpf permissions.tar /important/dir
tar -xpf permissions.tar -C /restore/location
```

## ⚠️ 注意事项

1. **权限计算**：八进制权限是累加的（r=4, w=2, x=1）
2. **递归操作**：`-R`选项会影响所有子目录和文件
3. **特殊权限**：SUID/SGID/sticky位有特定用途和安全含义
4. **文件系统限制**：某些文件系统可能不支持所有权限
5. **权限继承**：新建文件的权限受umask影响

## 🔗 相关命令

- `chown` - 更改文件所有者
- `chgrp` - 更改文件所属组
- `umask` - 设置文件创建默认权限
- `ls` - 查看文件权限
- `stat` - 显示文件详细信息

## 📚 学习路径

1. 理解权限系统：rwx权限和所有者概念
2. 掌握数字表示法：八进制权限计算
3. 学习符号表示法：ugo和+-操作
4. 理解特殊权限：SUID、SGID、sticky位
5. 掌握递归操作和批量修改

## 🎯 实际应用场景

- **系统安全**：设置适当的文件权限
- **Web开发**：配置网站文件权限
- **脚本开发**：设置脚本执行权限
- **系统管理**：维护系统文件权限

## 🎯 如果只记这一条命令

**最核心用法**: `chmod 755 filename`
- **用途**: 设置文件权限为755（所有者可读写执行，组和其他用户可读执行）
- **为什么**: 这是最常用的权限设置命令，适合可执行文件和目录
- **示例**: 
  ```bash
  chmod 755 script.sh
  # 设置脚本文件为可执行权限
  ```
