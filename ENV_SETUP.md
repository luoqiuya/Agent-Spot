# 环境变量配置说明

## 问题原因

在 PowerShell 中设置环境变量的语法与 CMD 不同，导致 API 密钥未被正确识别。

## 解决方案（推荐使用方法 1）

### 方法 1：使用 .env 文件（最简单）✅

1. **编辑 `.env` 文件**
   
   在项目根目录找到 `.env` 文件，将以下内容中的 `请在此处填入你的豆包API密钥` 替换为你的真实 API 密钥：
   
   ```
   COZE_WORKLOAD_IDENTITY_API_KEY=你的真实API密钥
   ```

2. **运行程序**
   
   ```powershell
   python src/main.py
   ```

   程序会自动加载 `.env` 文件中的配置。

### 方法 2：在 PowerShell 中设置环境变量

如果你不想使用 `.env` 文件，可以在每次运行前执行：

```powershell
$env:COZE_WORKLOAD_IDENTITY_API_KEY = "你的真实API密钥"
python src/main.py
```

**注意：** 
- ❌ 不要使用：`set COZE_WORKLOAD_IDENTITY_API_KEY=xxx`（这是 CMD 语法）
- ✅ 应该使用：`$env:COZE_WORKLOAD_IDENTITY_API_KEY = "xxx"`（这是 PowerShell 语法）

### 方法 3：永久设置系统环境变量

1. 右键点击"此电脑" → "属性" → "高级系统设置" → "环境变量"
2. 在"用户变量"或"系统变量"中新建：
   - 变量名：`COZE_WORKLOAD_IDENTITY_API_KEY`
   - 变量值：你的真实 API 密钥
3. **重启终端**后生效

## 验证配置

运行以下命令验证环境变量是否正确设置：

```powershell
python -c "import os; print('API Key:', '已设置' if os.getenv('COZE_WORKLOAD_IDENTITY_API_KEY') else '未设置')"
```

如果显示"已设置"，说明配置成功。

## 安全提示

⚠️ **重要：** `.env` 文件包含敏感信息，已被添加到 `.gitignore` 中，不会被提交到版本控制系统。请勿将 `.env` 文件分享给他人。
