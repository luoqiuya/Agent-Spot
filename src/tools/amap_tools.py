"""
高德地图API集成工具模块
提供地理编码、逆地理编码、周边搜索、距离计算等功能
"""

import os
import requests
from typing import Optional, Dict, List
from langchain.tools import tool


# 高德地图API配置
AMAP_API_KEY = "b5228be3522d0afb06e35fdcb0d2457e"
AMAP_BASE_URL = "https://restapi.amap.com/v3"


def _safe_request(method: str, url: str, **kwargs) -> Optional[Dict]:
    """
    安全发送HTTP请求

    Args:
        method: 请求方法
        url: 请求URL
        **kwargs: 其他请求参数

    Returns:
        响应JSON或None
    """
    try:
        response = requests.request(method, url, timeout=10, **kwargs)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return None


@tool
def geocode_address(address: str = "") -> str:
    """
    地理编码：将地址转换为经纬度坐标。

    Args:
        address: 要转换的地址，如"北京市朝阳区望京soho"

    Returns:
        经纬度坐标信息，格式为"经度,纬度"
    """
    if not address:
        return "请提供要转换的地址。"

    url = f"{AMAP_BASE_URL}/geocode/geo"
    params = {
        "key": AMAP_API_KEY,
        "address": address,
        "output": "json"
    }

    result = _safe_request("GET", url, params=params)

    if not result or result.get("status") != "1":
        return f"地理编码失败，请检查地址是否正确：{address}"

    geocodes = result.get("geocodes", [])
    if not geocodes:
        return f"未找到该地址的坐标信息：{address}"

    location = geocodes[0].get("location", "")
    province = geocodes[0].get("province", "")
    city = geocodes[0].get("city", "")
    district = geocodes[0].get("district", "")

    output = f"""
📍 地理编码结果

🏠 输入地址：{address}
📌 解析结果：{province}{city}{district}
🗺️ 经纬度坐标：{location}

💡 提示：该坐标可用于后续的周边搜索或距离计算。
"""

    return output.strip()


@tool
def reverse_geocode(latitude: float = 0, longitude: float = 0) -> str:
    """
    逆地理编码：将经纬度坐标转换为地址。

    Args:
        latitude: 纬度
        longitude: 经度

    Returns:
        地址信息
    """
    if latitude == 0 and longitude == 0:
        return "请提供有效的经纬度坐标。"

    url = f"{AMAP_BASE_URL}/geocode/regeo"
    params = {
        "key": AMAP_API_KEY,
        "location": f"{longitude},{latitude}",  # 高德API格式：经度,纬度
        "output": "json",
        "extensions": "all"
    }

    result = _safe_request("GET", url, params=params)

    if not result or result.get("status") != "1":
        return f"逆地理编码失败，请检查坐标是否正确：({longitude}, {latitude})"

    regeocode = result.get("regeocode", {})
    address_component = regeocode.get("addressComponent", {})

    province = address_component.get("province", "")
    city = address_component.get("city", "")
    district = address_component.get("district", "")
    township = address_component.get("township", "")
    street = address_component.get("streetNumber", {}).get("street", "")
    number = address_component.get("streetNumber", {}).get("number", "")

    formatted_address = regeocode.get("formatted_address", "")

    output = f"""
📍 逆地理编码结果

🗺️ 输入坐标：纬度 {latitude}, 经度 {longitude}
🏠 解析地址：{formatted_address}

📋 地址详情：
   省/市：{province}
   城市：{city if city else '未知'}
   区县：{district if district else '未知'}
   街道：{township}
"""

    return output.strip()


@tool
def search_nearby_attractions(
    latitude: float = 0,
    longitude: float = 0,
    keywords: str = "",
    radius: int = 5000
) -> str:
    """
    周边搜索：搜索指定坐标附近的景点。

    Args:
        latitude: 中心点纬度
        longitude: 中心点经度
        keywords: 搜索关键词，如"景点"、"公园"、"博物馆"
        radius: 搜索半径（米），默认5000米，最大50000米

    Returns:
        周边景点列表
    """
    if latitude == 0 and longitude == 0:
        return "请提供有效的经纬度坐标。"

    # 限制搜索半径
    radius = min(radius, 50000)

    url = f"{AMAP_BASE_URL}/place/around"
    params = {
        "key": AMAP_API_KEY,
        "location": f"{longitude},{latitude}",  # 高德格式：经度,纬度
        "keywords": keywords if keywords else "景点,旅游",
        "types": "风景名胜|公园|博物馆|展览馆|寺庙|古建筑",
        "radius": radius,
        "offset": 10,
        "page": 1,
        "extensions": "all",
        "output": "json"
    }

    result = _safe_request("GET", url, params=params)

    if not result or result.get("status") != "1":
        return f"周边搜索失败，请检查坐标是否正确：({longitude}, {latitude})"

    pois = result.get("pois", [])
    count = result.get("count", "0")

    if not pois:
        return f"""
🔍 周边搜索结果

📍 搜索中心：纬度 {latitude}, 经度 {longitude}
📏 搜索半径：{radius}米
🎯 关键词：{keywords if keywords else "景点"}

未找到符合条件的景点，请尝试扩大搜索范围或更换关键词。
"""

    output = f"""
🔍 周边景点搜索结果

📍 搜索中心：纬度 {latitude}, 经度 {longitude}
📏 搜索半径：{radius}米
🎯 关键词：{keywords if keywords else "景点"}
📊 共找到：{count} 个结果

"""

    for i, poi in enumerate(pois[:10], 1):  # 最多显示10个
        name = poi.get("name", "未知")
        address = poi.get("address", "暂无地址")
        distance = poi.get("distance", "未知")
        type_name = poi.get("type", "未知")
        location = poi.get("location", "")

        output += f"{i}. 📍 【{name}】\n"
        output += f"   🏷️ 类型：{type_name}\n"
        output += f"   📍 地址：{address}\n"
        output += f"   📏 距离：约{distance}米\n"
        if location:
            lng, lat = location.split(",")
            output += f"   🗺️ 坐标：纬度{lat}, 经度{lng}\n"
        output += "\n"

    output += "💡 提示：以上数据来自高德地图，可能包含非景点类POI。\n"

    return output.strip()


@tool
def search_attractions_by_keyword(keywords: str = "", city: str = "") -> str:
    """
    关键词搜索：搜索景点POI信息。

    Args:
        keywords: 搜索关键词，如"故宫"、"西湖"、"博物馆"
        city: 搜索城市，如"北京"、"杭州"，为空则全国搜索

    Returns:
        景点搜索结果列表
    """
    if not keywords:
        return "请提供搜索关键词。"

    url = f"{AMAP_BASE_URL}/place/text"
    params = {
        "key": AMAP_API_KEY,
        "keywords": keywords,
        "types": "风景名胜|公园|博物馆|展览馆|寺庙|古建筑|AAAAA景区|AAAA景区",
        "city": city if city else "全国",
        "citylimit": True if city else False,
        "offset": 10,
        "page": 1,
        "extensions": "all",
        "output": "json"
    }

    result = _safe_request("GET", url, params=params)

    if not result or result.get("status") != "1":
        return f"关键词搜索失败，请检查关键词是否正确：{keywords}"

    pois = result.get("pois", [])
    count = result.get("count", "0")

    if not pois:
        return f"""
🔍 关键词搜索结果

🎯 搜索关键词：{keywords}
🏙️ 搜索城市：{city if city else "全国"}

未找到符合条件的景点，请尝试更换关键词。
"""

    city_hint = f"在 {city} " if city else ""

    output = f"""
🔍 景点搜索结果 {city_hint}

🎯 搜索关键词：{keywords}
🏙️ 搜索城市：{city if city else "全国"}
📊 共找到：{count} 个结果

"""

    for i, poi in enumerate(pois[:10], 1):
        name = poi.get("name", "未知")
        address = poi.get("address", "暂无地址")
        type_name = poi.get("type", "未知")
        location = poi.get("location", "")
        tel = poi.get("tel", "")
        business_extension = poi.get("business_area", "")

        output += f"{i}. 📍 【{name}】\n"
        output += f"   🏷️ 类型：{type_name}\n"
        output += f"   📍 地址：{address}\n"
        if business_extension:
            output += f"   🏬 商圈：{business_extension}\n"
        if tel:
            output += f"   📞 电话：{tel}\n"
        if location:
            lng, lat = location.split(",")
            output += f"   🗺️ 坐标：纬度{lat}, 经度{lng}\n"
        output += "\n"

    output += "💡 提示：以上数据来自高德地图POI信息。\n"

    return output.strip()


@tool
def calculate_distance(
    origin_lat: float = 0,
    origin_lng: float = 0,
    destination_lat: float = 0,
    destination_lng: float = 0,
    origin_name: str = "",
    destination_name: str = ""
) -> str:
    """
    距离测量：计算两个地点之间的距离。

    Args:
        origin_lat: 起点纬度
        origin_lng: 起点经度
        destination_lat: 终点纬度
        destination_lng: 终点经度
        origin_name: 起点名称（可选）
        destination_name: 终点名称（可选）

    Returns:
        距离计算结果
    """
    if origin_lat == 0 and origin_lng == 0:
        return "请提供有效的起点坐标。"

    if destination_lat == 0 and destination_lng == 0:
        return "请提供有效的终点坐标。"

    url = f"{AMAP_BASE_URL}/distance"
    params = {
        "key": AMAP_API_KEY,
        "origin": f"{origin_lng},{origin_lat}",  # 起点：经度,纬度
        "destination": f"{destination_lng},{destination_lat}",  # 终点：经度,纬度
        "type": "1"  # 直线距离
    }

    result = _safe_request("GET", url, params=params)

    if not result or result.get("status") != "1":
        return "距离计算失败，请检查坐标是否正确。"

    results = result.get("results", [])

    if not results:
        return "距离计算失败，未获取到结果。"

    route = results[0]
    distance = route.get("distance", "未知")
    duration = route.get("duration", "未知")

    # 转换距离
    try:
        dist_km = int(distance) / 1000
        distance_str = f"{dist_km:.2f}公里"
    except:
        distance_str = f"{distance}米"

    # 转换时间（秒转为时分秒）
    try:
        dur_sec = int(duration)
        hours = dur_sec // 3600
        minutes = (dur_sec % 3600) // 60
        seconds = dur_sec % 60
        if hours > 0:
            duration_str = f"{hours}小时{minutes}分钟"
        elif minutes > 0:
            duration_str = f"{minutes}分钟{seconds}秒"
        else:
            duration_str = f"{seconds}秒"
    except:
        duration_str = "未知"

    output = f"""
📏 距离计算结果

📍 起点：{origin_name if origin_name else f'坐标({origin_lng}, {origin_lat})'}
📍 终点：{destination_name if destination_name else f'坐标({destination_lng}, {destination_lat})'}

📊 计算结果：
   📏 直线距离：{distance_str}
   ⏱️ 预估时间：{duration_str}（仅供参考）

💡 提示：以上为直线距离，实际路程可能更长。
"""

    return output.strip()


@tool
def get_location_by_ip() -> str:
    """
    根据IP地址获取当前位置信息。

    Returns:
        当前IP地址对应的地理位置信息
    """
    # 使用高德IP定位API
    url = f"{AMAP_BASE_URL}/ip"
    params = {
        "key": AMAP_API_KEY,
        "output": "json"
    }

    result = _safe_request("GET", url, params=params)

    if not result or result.get("status") != "1":
        return "获取位置信息失败。"

    city = result.get("city", "未知")
    province = result.get("province", "未知")
    adcode = result.get("adcode", "未知")
    rectangle = result.get("rectangle", "")

    output = f"""
📍 根据IP定位当前位置

🏠 当前所在城市：{city}
🏢 所属省份：{province}
🔢 区域编码：{adcode}

💡 提示：IP定位存在一定误差，仅供参考。
"""

    return output.strip()
