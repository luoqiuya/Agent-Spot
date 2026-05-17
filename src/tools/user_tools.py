"""
用户管理工具模块
提供用户登录、偏好设置、反馈收集等功能
"""

from typing import Dict, Optional
from langchain.tools import tool


# 模拟用户数据存储
USERS_DB: Dict[str, Dict] = {
    "admin": {
        "username": "admin",
        "password": "admin123",
        "role": "admin",
        "preferences": {}
    }
}

# 当前登录用户
CURRENT_USER: Optional[Dict] = None

# 用户偏好设置
USER_PREFERENCES: Dict[str, Dict] = {}

# 用户反馈记录
FEEDBACK_RECORDS: list = []


@tool
def user_login(username: str = "", password: str = "") -> str:
    """
    用户登录系统。

    Args:
        username: 用户名
        password: 密码

    Returns:
        登录结果信息
    """
    if not username or not password:
        return "请提供用户名和密码。"

    global CURRENT_USER

    # 模拟登录验证
    user = USERS_DB.get(username)
    if user and user["password"] == password:
        CURRENT_USER = user
        role_msg = "管理员" if user["role"] == "admin" else "普通用户"
        return f"""
✅ 登录成功！

👤 用户名：{username}
👔 角色：{role_msg}

欢迎回来！您现在可以：
- 普通用户：浏览景点、设置偏好、提交反馈
- 管理员：浏览景点、管理数据（模拟）、查看反馈
"""
    else:
        return "❌ 登录失败，用户名或密码错误。"


@tool
def user_logout() -> str:
    """
    用户退出登录。

    Returns:
        退出结果信息
    """
    global CURRENT_USER

    if CURRENT_USER:
        username = CURRENT_USER["username"]
        CURRENT_USER = None
        return f"👋 {username} 已成功退出登录。"
    else:
        return "您还未登录。"


@tool
def set_user_preferences(
    favorite_categories: str = "",
    budget: str = "",
    preferred_duration: str = ""
) -> str:
    """
    设置用户偏好，用于个性化景点推荐。

    Args:
        favorite_categories: 喜欢的景点分类，多个用逗号分隔，如"自然风光,历史古迹"
        budget: 预算范围，如"100元以下"、"100-300元"、"300元以上"
        preferred_duration: 偏好游玩时长，如"半天"、"1天"、"1-2天"

    Returns:
        偏好设置结果
    """
    global USER_PREFERENCES, CURRENT_USER

    # 使用默认用户ID或登录用户ID
    user_id = CURRENT_USER["username"] if CURRENT_USER else "guest"

    if user_id not in USER_PREFERENCES:
        USER_PREFERENCES[user_id] = {}

    preferences = USER_PREFERENCES[user_id]

    if favorite_categories:
        preferences["favorite_categories"] = [cat.strip() for cat in favorite_categories.split(",")]

    if budget:
        preferences["budget"] = budget

    if preferred_duration:
        preferences["preferred_duration"] = preferred_duration

    # 更新用户数据
    if user_id in USERS_DB:
        USERS_DB[user_id]["preferences"] = preferences

    output = "\n✅ 偏好设置已更新！\n"
    output += "=" * 40 + "\n"

    if preferences:
        output += "📋 当前偏好设置：\n"
        if "favorite_categories" in preferences:
            output += f"   🏷️ 喜欢分类：{', '.join(preferences['favorite_categories'])}\n"
        if "budget" in preferences:
            output += f"   💰 预算范围：{preferences['budget']}\n"
        if "preferred_duration" in preferences:
            output += f"   ⏱️ 游玩时长：{preferences['preferred_duration']}\n"
    else:
        output += "   暂无偏好设置\n"

    output += "=" * 40 + "\n"
    output += "\n💡 系统将根据您的偏好为您推荐更合适的景点~"

    return output


@tool
def get_user_preferences() -> str:
    """
    获取当前用户的偏好设置。

    Returns:
        当前用户的偏好设置信息
    """
    global USER_PREFERENCES, CURRENT_USER

    user_id = CURRENT_USER["username"] if CURRENT_USER else "guest"

    preferences = USER_PREFERENCES.get(user_id, {})

    output = "\n📋 用户偏好设置\n"
    output += "=" * 40 + "\n"

    if preferences:
        output += f"👤 用户：{user_id}\n\n"
        if "favorite_categories" in preferences:
            output += f"🏷️ 喜欢分类：{', '.join(preferences['favorite_categories'])}\n"
        if "budget" in preferences:
            output += f"💰 预算范围：{preferences['budget']}\n"
        if "preferred_duration" in preferences:
            output += f"⏱️ 游玩时长：{preferences['preferred_duration']}\n"
    else:
        output += "   暂无偏好设置\n"
        output += "\n💡 您可以使用「设置偏好」功能来告诉我您的喜好~"

    output += "=" * 40 + "\n"

    return output


@tool
def collect_feedback(
    rating: int = 0,
    comment: str = "",
    suggestion: str = ""
) -> str:
    """
    收集用户对景点推荐服务的满意度反馈。

    Args:
        rating: 满意度评分（1-5星）
        comment: 简短评价
        suggestion: 改进建议

    Returns:
        反馈提交结果
    """
    global FEEDBACK_RECORDS, CURRENT_USER

    if rating < 1 or rating > 5:
        return "⚠️ 请提供1-5星的满意度评分。"

    user_id = CURRENT_USER["username"] if CURRENT_USER else "guest"

    feedback = {
        "user_id": user_id,
        "rating": rating,
        "comment": comment,
        "suggestion": suggestion
    }

    FEEDBACK_RECORDS.append(feedback)

    stars = "⭐" * rating

    output = f"""
✅ 感谢您的反馈！

👤 用户：{user_id}
⭐ 满意度：{stars}（{rating}星）
💬 评价：{comment if comment else '未填写'}
💡 建议：{suggestion if suggestion else '未填写'}

🙏 您的反馈是我们改进服务的动力！
"""

    return output


@tool
def get_personalized_recommendations() -> str:
    """
    根据用户偏好获取个性化景点推荐。

    Returns:
        基于用户偏好的景点推荐列表
    """
    global USER_PREFERENCES, CURRENT_USER

    user_id = CURRENT_USER["username"] if CURRENT_USER else "guest"
    preferences = USER_PREFERENCES.get(user_id, {})

    if not preferences:
        return """
📋 您还未设置偏好设置。

💡 建议先告诉我您的偏好，例如：
- 喜欢什么类型的景点（自然风光、历史古迹、主题公园等）
- 预算范围
- 游玩时长偏好

这样我可以为您提供更精准的个性化推荐！
"""

    # 调用推荐工具
    from .attraction_tools import recommend_attractions

    category = preferences.get("favorite_categories", [""])[0] if preferences.get("favorite_categories") else ""
    duration = preferences.get("preferred_duration", "")
    budget = preferences.get("budget", "")

    # 解析预算
    max_cost = 0
    if budget:
        if "100元以下" in budget or "100以下" in budget:
            max_cost = 100
        elif "100-300" in budget:
            max_cost = 300
        elif "300元以上" in budget or "300以上" in budget:
            max_cost = 99999

    result = recommend_attractions(
        category=category,
        max_cost=max_cost if max_cost > 0 else 0,
        duration=duration
    )

    return f"\n🎯 根据您的偏好为您推荐：\n\n{result}"


# ========== 管理员功能（模拟）==========


@tool
def admin_add_attraction(attraction_info: str = "") -> str:
    """
    管理员模拟添加景点（仅返回操作日志）。

    Args:
        attraction_info: 景点信息（JSON格式）

    Returns:
        操作日志
    """
    global CURRENT_USER

    # 检查权限
    if not CURRENT_USER or CURRENT_USER.get("role") != "admin":
        return "❌ 只有管理员才能执行此操作。"

    if not attraction_info:
        return "⚠️ 请提供景点信息。"

    # 模拟添加操作日志
    log = f"""
[管理员操作日志]
操作时间：2024-01-01 12:00:00
操作用户：{CURRENT_USER['username']}
操作类型：ADD_ATTACTION
操作数据：{attraction_info}
状态：模拟成功（实际未写入数据库）
"""
    return log


@tool
def admin_update_attraction(attraction_id: str = "", updates: str = "") -> str:
    """
    管理员模拟更新景点（仅返回操作日志）。

    Args:
        attraction_id: 景点ID
        updates: 更新内容（JSON格式）

    Returns:
        操作日志
    """
    global CURRENT_USER

    # 检查权限
    if not CURRENT_USER or CURRENT_USER.get("role") != "admin":
        return "❌ 只有管理员才能执行此操作。"

    if not attraction_id or not updates:
        return "⚠️ 请提供景点ID和更新内容。"

    log = f"""
[管理员操作日志]
操作时间：2024-01-01 12:00:00
操作用户：{CURRENT_USER['username']}
操作类型：UPDATE_ATTACTION
目标景点ID：{attraction_id}
更新内容：{updates}
状态：模拟成功（实际未写入数据库）
"""
    return log


@tool
def admin_delete_attraction(attraction_id: str = "") -> str:
    """
    管理员模拟删除景点（仅返回操作日志）。

    Args:
        attraction_id: 景点ID

    Returns:
        操作日志
    """
    global CURRENT_USER

    # 检查权限
    if not CURRENT_USER or CURRENT_USER.get("role") != "admin":
        return "❌ 只有管理员才能执行此操作。"

    if not attraction_id:
        return "⚠️ 请提供景点ID。"

    log = f"""
[管理员操作日志]
操作时间：2024-01-01 12:00:00
操作用户：{CURRENT_USER['username']}
操作类型：DELETE_ATTACTION
目标景点ID：{attraction_id}
状态：模拟成功（实际未写入数据库）
"""
    return log


@tool
def admin_view_feedback() -> str:
    """
    管理员查看用户反馈记录（仅返回操作日志）。

    Returns:
        反馈统计信息
    """
    global CURRENT_USER, FEEDBACK_RECORDS

    # 检查权限
    if not CURRENT_USER or CURRENT_USER.get("role") != "admin":
        return "❌ 只有管理员才能执行此操作。"

    if not FEEDBACK_RECORDS:
        return "📋 目前暂无用户反馈记录。"

    # 统计评分
    total = len(FEEDBACK_RECORDS)
    ratings = [f["rating"] for f in FEEDBACK_RECORDS]
    avg_rating = sum(ratings) / total

    output = f"""
[管理员操作日志]
操作时间：2024-01-01 12:00:00
操作用户：{CURRENT_USER['username']}
操作类型：VIEW_FEEDBACK
状态：模拟成功

📊 反馈统计：
   总反馈数：{total}
   平均满意度：{avg_rating:.1f}星

💡 如需查看详细反馈，请访问管理后台。
"""
    return output
