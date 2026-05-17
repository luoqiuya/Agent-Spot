"""
纯景点信息智能体（Attraction Agent）
专注于景点信息查询、推荐、比较等服务
本地版本 - 无 Coze 平台依赖
"""

import os
import json
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langgraph.graph import MessagesState
from storage.memory.memory_saver import get_memory_saver

# 配置文件路径
LLM_CONFIG = "config/agent_llm_config.json"


class AgentState(MessagesState):
    """Agent 状态管理，包含消息历史"""
    pass


def build_agent():
    """
    构建景点信息智能体（本地版本）

    Returns:
        配置好的 Agent 实例
    """
    # 读取模型配置
    workspace_path = os.getenv("COZE_WORKSPACE_PATH", str(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))))
    config_path = os.path.join(workspace_path, LLM_CONFIG)

    with open(config_path, 'r', encoding='utf-8') as f:
        cfg = json.load(f)

    # 获取 API 凭证
    api_key = os.getenv("COZE_WORKLOAD_IDENTITY_API_KEY")
    base_url = os.getenv("COZE_INTEGRATION_MODEL_BASE_URL")

    if not api_key:
        raise ValueError("未设置 COZE_WORKLOAD_IDENTITY_API_KEY 环境变量")

    if not base_url:
        base_url = "https://ark.cn-beijing.volces.com/api/v3"

    # 初始化 LLM
    llm = ChatOpenAI(
        model=cfg['config'].get("model", "doubao-seed-2-0-pro-260215"),
        api_key=api_key,
        base_url=base_url,
        temperature=cfg['config'].get('temperature', 0.7),
        top_p=cfg['config'].get('top_p', 0.9),
        max_completion_tokens=cfg['config'].get('max_completion_tokens', 10000),
        streaming=True,
        timeout=cfg['config'].get('timeout', 600),
        extra_body={
            "thinking": {
                "type": cfg['config'].get('thinking', 'disabled')
            }
        }
    )

    # 导入工具
    from tools.attraction_tools import (
        recommend_attractions,
        get_attraction_info,
        compare_attractions,
        list_categories
    )
    from tools.user_tools import (
        user_login,
        user_logout,
        set_user_preferences,
        get_user_preferences,
        collect_feedback,
        get_personalized_recommendations,
        admin_add_attraction,
        admin_update_attraction,
        admin_delete_attraction,
        admin_view_feedback
    )
    from tools.amap_tools import (
        geocode_address,
        reverse_geocode,
        search_nearby_attractions,
        search_attractions_by_keyword,
        calculate_distance,
        get_location_by_ip
    )

    # 工具列表
    tools = [
        # 景点查询推荐工具
        recommend_attractions,
        get_attraction_info,
        compare_attractions,
        list_categories,
        # 高德地图工具
        geocode_address,
        reverse_geocode,
        search_nearby_attractions,
        search_attractions_by_keyword,
        calculate_distance,
        get_location_by_ip,
        # 用户管理工具
        user_login,
        user_logout,
        set_user_preferences,
        get_user_preferences,
        collect_feedback,
        get_personalized_recommendations,
        # 管理员工具（模拟）
        admin_add_attraction,
        admin_update_attraction,
        admin_delete_attraction,
        admin_view_feedback
    ]

    # 获取系统提示词
    sp = cfg.get("sp", "")

    # 构建 Agent
    agent = create_agent(
        model=llm,
        system_prompt=sp,
        tools=tools,
        checkpointer=get_memory_saver(),
        state_schema=AgentState,
    )

    return agent


# ========== Agent 运行时配置 ==========

def get_agent_info():
    """
    获取 Agent 信息，用于调试和验证
    """
    return {
        "name": "纯景点信息智能体",
        "version": "1.0.0",
        "description": "专注于景点信息查询、推荐、比较的智能助手",
        "capabilities": [
            "景点推荐",
            "景点查询",
            "景点比较",
            "用户管理",
            "满意度反馈"
        ],
        "boundaries": [
            "不提供美食推荐",
            "不提供住宿推荐",
            "不提供交通规划",
            "不提供完整行程规划"
        ]
    }
