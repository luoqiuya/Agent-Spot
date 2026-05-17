"""
景点查询推荐工具模块
提供景点推荐、查询、比较等功能的工具函数
"""

from typing import List, Dict, Optional
from langchain.tools import tool

from .attraction_data import attraction_store, Attraction


def _format_attraction(attr: Attraction) -> str:
    """格式化景点信息为标准输出模板"""
    return f"""
📍 【{attr.name}】
   🏷️ 分类：{attr.category}
   ⭐ 评分：{attr.rating}分
   📍 地址：{attr.address}
   🕘 开放时间：{attr.open_time}
   💰 参考费用：{'免费' if attr.cost == 0 else f'{attr.cost:.0f}元/人'}
   ⏱️ 建议游玩：{attr.suggested_duration}
   🍜 特色美食：{attr.food_description}
"""


@tool
def recommend_attractions(
    category: str = "",
    min_rating: float = 0,
    max_cost: float = 0,
    duration: str = "",
    keywords: str = ""
) -> str:
    """
    根据用户偏好推荐景点。

    Args:
        category: 景点分类，如"自然风光"、"历史古迹"、"主题公园"、"博物馆"、"游乐园"、"动物园"、"植物园"等
        min_rating: 最低评分要求（0-5）
        max_cost: 最高预算（元），0表示不限制
        duration: 游玩时间偏好，如"半天"、"1天"、"1-2天"、"2-3天"
        keywords: 关键词搜索，可以是景点名称或相关描述

    Returns:
        符合条件的景点列表，按评分排序
    """
    results: List[Attraction] = attraction_store.get_all()

    # 按分类筛选
    if category:
        results = [a for a in results if category in a.category]

    # 按评分筛选
    if min_rating > 0:
        results = [a for a in results if a.rating >= min_rating]

    # 按费用筛选
    if max_cost > 0:
        results = [a for a in results if a.cost <= max_cost]

    # 按游玩时间筛选
    if duration:
        if "1天" in duration and "2" not in duration:
            results = [a for a in results if "1天" in a.suggested_duration and "2" not in a.suggested_duration]
        elif "2" in duration or "多天" in duration:
            results = [a for a in results if "2" in a.suggested_duration or "1-2天" in a.suggested_duration]
        elif "半天" in duration or "3-4小时" in duration or "4-6小时" in duration:
            results = [a for a in results if "半天" in a.suggested_duration or "3-4小时" in a.suggested_duration or "4-6小时" in a.suggested_duration]

    # 关键词搜索
    if keywords:
        kw_lower = keywords.lower()
        results = [
            a for a in results
            if kw_lower in a.name.lower()
            or kw_lower in a.category.lower()
            or kw_lower in a.food_description.lower()
            or kw_lower in a.address.lower()
        ]

    # 按评分降序排序
    results.sort(key=lambda x: x.rating, reverse=True)

    if not results:
        return "抱歉，没有找到符合条件的景点。请尝试调整筛选条件。"

    # 格式化输出
    output = f"\n🌟 为您找到 {len(results)} 个符合条件的景点：\n"
    for i, attr in enumerate(results[:10], 1):  # 最多返回10个
        output += f"\n{'='*50}\n"
        output += f"{i}. {_format_attraction(attr)}"

    output += "\n" + "="*50
    output += "\n\n💡 小提示：输入景点名称可以查询详细信息，或选择多个景点进行比较~"

    return output


@tool
def get_attraction_info(attraction_name: str = "", attraction_id: str = "") -> str:
    """
    查询单个景点的详细信息。

    Args:
        attraction_name: 景点名称（支持模糊匹配）
        attraction_id: 景点ID（精确匹配）

    Returns:
        景点的完整属性信息
    """
    attr: Optional[Attraction] = None

    # 优先按ID查询
    if attraction_id:
        attr = attraction_store.get_by_id(attraction_id)

    # 再按名称查询
    if not attr and attraction_name:
        attr = attraction_store.get_by_name(attraction_name)

    if not attr:
        # 尝试模糊搜索
        search_results = attraction_store.search(attraction_name)
        if search_results:
            attr = search_results[0]
        else:
            return f"抱歉，未找到名为「{attraction_name}」的景点。请检查名称是否正确。"

    return f"""
📍 【{attr.name}】景点详情
{'='*50}
🏷️ 景点ID：{attr.id}
🏷️ 分类：{attr.category}
⭐ 综合评分：{attr.rating}分
📍 详细地址：{attr.address}
🗺️ 地理坐标：纬度 {attr.latitude}, 经度 {attr.longitude}
🕘 开放时间：{attr.open_time}
⏱️ 建议游玩时长：{attr.suggested_duration}
💰 参考门票费用：{'免费参观' if attr.cost == 0 else f'{attr.cost:.0f}元/人'}
🍜 特色美食推荐：{attr.food_description}
{'='*50}
"""


@tool
def compare_attractions(attraction_names: str = "") -> str:
    """
    比较多个景点的各项指标。

    Args:
        attraction_names: 要比较的景点名称列表，用逗号分隔，如"故宫,长城,颐和园"

    Returns:
        景点的对比表格和简要分析
    """
    if not attraction_names:
        return "请提供要比较的景点名称（用逗号分隔），例如：故宫,长城,颐和园"

    names = [name.strip() for name in attraction_names.split(",")]
    attractions: List[Attraction] = []

    for name in names:
        attr = attraction_store.get_by_name(name)
        if attr:
            attractions.append(attr)
        else:
            # 尝试搜索
            search_results = attraction_store.search(name)
            if search_results:
                attractions.append(search_results[0])

    if len(attractions) < 2:
        return "请至少提供2个有效的景点名称进行对比。"

    # 构建对比表格
    output = "\n📊 景点对比分析\n"
    output += "=" * 80 + "\n\n"

    # 表头
    output += f"{'景点名称':<15} | {'分类':<10} | {'评分':<6} | {'费用':<8} | {'建议时长':<10}\n"
    output += "-" * 80 + "\n"

    for attr in attractions:
        cost_str = "免费" if attr.cost == 0 else f"{attr.cost:.0f}元"
        output += f"{attr.name:<15} | {attr.category:<10} | {attr.rating:<6} | {cost_str:<8} | {attr.suggested_duration:<10}\n"

    output += "-" * 80 + "\n"

    # 简要分析
    output += "\n📝 对比分析：\n"

    # 评分最高的
    best_rating = max(attractions, key=lambda x: x.rating)
    output += f"   ⭐ 评分最高：{best_rating.name}（{best_rating.rating}分）\n"

    # 费用最低的
    cheapest = min(attractions, key=lambda x: x.cost)
    if cheapest.cost == 0:
        output += f"   💰 免费景点：{cheapest.name}\n"
    else:
        output += f"   💰 费用最低：{cheapest.name}（{cheapest.cost:.0f}元）\n"

    # 游玩时间最短的
    # 这里简化处理，假设时间越短越适合短途
    shortest = min(attractions, key=lambda x: len(x.suggested_duration) if "天" not in x.suggested_duration else 100)
    output += f"   ⏱️ 适合短时游玩：{shortest.name}（{shortest.suggested_duration}）\n"

    # 分类统计
    categories = {}
    for attr in attractions:
        categories[attr.category] = categories.get(attr.category, 0) + 1

    output += f"\n   🏷️ 分类分布：{', '.join([f'{k}({v})' for k, v in categories.items()])}\n"

    output += "\n" + "=" * 80
    output += "\n💡 温馨提示：以上信息仅供参考，具体以景区官方公布为准。\n"

    return output


@tool
def list_categories() -> str:
    """
    列出所有可用的景点分类。

    Returns:
        景点分类列表
    """
    categories = set()
    for attr in attraction_store.get_all():
        categories.add(attr.category)

    categories_list = sorted(list(categories))

    output = "\n🏷️ 景点分类列表\n"
    output += "=" * 40 + "\n"

    for i, cat in enumerate(categories_list, 1):
        count = len(attraction_store.filter_by_category(cat))
        output += f"{i}. {cat}（{count}个景点）\n"

    output += "=" * 40 + "\n"
    output += "\n💡 您可以按分类进行景点推荐，例如：推荐自然风光的景点\n"

    return output
