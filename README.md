# 纯景点信息智能体 - 本地命令行版

专注于景点信息查询、推荐、比较的智能助手

## 功能特性

- ✅ 景点推荐（按分类、评分、预算、游玩时长筛选）
- ✅ 景点查询（名称、ID精确查询）
- ✅ 景点比较（多景点对比）
- ✅ 高德地图集成（地理编码、周边搜索、距离计算）
- ✅ 用户偏好设置
- ✅ 满意度反馈收集
- ✅ 管理员功能（模拟）

## 安装

```bash
# 使用 uv（推荐）
uv sync

# 或使用 pip
pip install -e .
```

## 配置

复制环境变量示例文件并配置：

```bash
cp .env.example .env
```

编辑 `.env` 文件，填入你的 API Key：

```bash
COZE_WORKLOAD_IDENTITY_API_KEY=你的豆包API密钥
COZE_INTEGRATION_MODEL_BASE_URL=https://ark.cn-beijing.volces.com/api/v3
COZE_WORKSPACE_PATH=/path/to/project
```

## 使用

### 交互模式（推荐）

```bash
python src/main.py
```

### 测试模式

```bash
python src/main.py --test
```

### 单条消息模式

```bash
python src/main.py -m "推荐自然风光的景点"
```

## 示例命令

```
推荐景点：
- '推荐自然风光的景点'
- '推荐评分4.5以上的景点'
- '推荐预算200元以内的景点'

查询景点：
- '查询故宫博物院'
- '查询杭州西湖'

比较景点：
- '比较故宫和长城'

高德地图：
- '搜索故宫附近的景点'
- '将地址转换为坐标'
- '计算故宫到天安门的距离'

用户管理：
- '设置偏好：喜欢博物馆，预算200元'
- '提交反馈：5星好评'
```

## API Key 获取

### 豆包大模型 API Key

1. 访问 [火山引擎控制台](https://console.volcengine.com/ark)
2. 注册并完成实名认证
3. 开通方舟大模型服务
4. 创建 API Key

### 高德地图 API Key

1. 访问 [高德开放平台](https://lbs.amap.com/)
2. 注册开发者账号
3. 创建应用并获取 API Key

## 系统要求

- Python 3.10+
- 网络连接（用于调用大模型 API）
- 豆包大模型 API Key

## 限制说明

- 不提供美食推荐
- 不提供住宿推荐
- 不提供交通规划
- 不提供完整行程规划
- 记忆不持久化（重启后丢失）

## 许可证

MIT License
