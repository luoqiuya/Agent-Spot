#!/usr/bin/env python3
"""
快速测试脚本：验证所有依赖是否已正确安装和配置
"""

import sys
from pathlib import Path

# 添加项目根目录到路径
PROJECT_ROOT = Path(__file__).parent
sys.path.insert(0, str(PROJECT_ROOT))

print("=" * 60)
print("🔍 依赖检查")
print("=" * 60)

# 检查核心依赖
dependencies = [
    ("langchain", "langchain"),
    ("langchain_openai", "langchain-openai"),
    ("langgraph", "langgraph"),
    ("pydantic", "pydantic"),
    ("requests", "requests"),
]

all_ok = True
for module_name, package_name in dependencies:
    try:
        __import__(module_name)
        print(f"✅ {module_name}")
    except ImportError as e:
        print(f"❌ {module_name} - 未安装")
        all_ok = False

print()

# 检查工具模块
print("=" * 60)
print("🔧 工具模块检查")
print("=" * 60)

tool_modules = [
    "tools.amap_tools",
    "tools.attraction_tools",
    "tools.user_tools",
]

for module_name in tool_modules:
    try:
        __import__(module_name)
        print(f"✅ {module_name}")
    except ImportError as e:
        print(f"❌ {module_name} - {str(e)}")
        all_ok = False

print()

# 检查环境变量
print("=" * 60)
print("🌍 环境变量检查")
print("=" * 60)

import os
env_vars = [
    "COZE_WORKLOAD_IDENTITY_API_KEY",
    "COZE_INTEGRATION_MODEL_BASE_URL",
    "COZE_WORKSPACE_PATH",
]

for var in env_vars:
    value = os.getenv(var)
    if value:
        if var == "COZE_WORKLOAD_IDENTITY_API_KEY":
            print(f"✅ {var}: 已设置 ({value[:10]}...)")
        else:
            print(f"✅ {var}: {value}")
    else:
        print(f"❌ {var}: 未设置")
        all_ok = False

print()
print("=" * 60)
if all_ok:
    print("✅ 所有检查通过！可以运行程序了。")
else:
    print("⚠️  存在一些问题，请根据上述提示进行修复。")
print("=" * 60)
