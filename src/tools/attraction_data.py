"""
景点数据存储模块
存储景点基础数据，支持推荐、查询、比较功能
"""

from typing import Dict, List, Optional
from dataclasses import dataclass, asdict
from datetime import datetime


@dataclass
class Attraction:
    """景点实体类"""
    id: str                    # 景点ID
    name: str                  # 景点名称
    address: str                # 地址
    latitude: float            # 纬度
    longitude: float           # 经度
    open_time: str             # 开放时间
    suggested_duration: str    # 建议游玩时间
    rating: float              # 评分 (1-5)
    category: str              # 分类：自然风光/历史古迹/主题公园/博物馆/游乐园/动物园/植物园等
    cost: float                # 参考费用（元）
    food_description: str      # 特色美食描述

    def to_dict(self) -> Dict:
        return asdict(self)


# 景点模拟数据
ATTACTIONS_DATA: List[Attraction] = [
    Attraction(
        id="attr_001",
        name="故宫博物院",
        address="北京市东城区景山前街4号",
        latitude=39.9163,
        longitude=116.3972,
        open_time="08:30-17:00（周一闭馆）",
        suggested_duration="4-6小时",
        rating=4.8,
        category="历史古迹",
        cost=60.0,
        food_description="附近有老北京炸酱面、豆汁儿等传统小吃，故宫神武门外有角楼咖啡可休憩"
    ),
    Attraction(
        id="attr_002",
        name="长城（八达岭）",
        address="北京市延庆区八达岭镇",
        latitude=40.3580,
        longitude=116.5704,
        open_time="07:00-18:00（旺季可能延长）",
        suggested_duration="3-5小时",
        rating=4.7,
        category="历史古迹",
        cost=45.0,
        food_description="景区内有长城雪糕、烤红薯等特色小吃，延庆区有著名的永宁豆腐"
    ),
    Attraction(
        id="attr_003",
        name="西湖",
        address="浙江省杭州市西湖区西湖风景名胜区",
        latitude=30.2465,
        longitude=120.1480,
        open_time="全天开放（游船项目有运营时间）",
        suggested_duration="半天至一天",
        rating=4.9,
        category="自然风光",
        cost=0.0,
        food_description="西湖醋鱼、东坡肉、叫化鸡是必尝美食，断桥边有西湖莲蓬、桂花糕等时令点心"
    ),
    Attraction(
        id="attr_004",
        name="张家界国家森林公园",
        address="湖南省张家界市武陵源区",
        latitude=29.1170,
        longitude=110.4460,
        open_time="07:00-18:00",
        suggested_duration="1-2天",
        rating=4.6,
        category="自然风光",
        cost=225.0,
        food_description="土家三下锅、岩耳炖鸡、湘西腊肉是当地特色美食"
    ),
    Attraction(
        id="attr_005",
        name="迪士尼乐园",
        address="上海市浦东新区川沙镇黄赵路310号",
        latitude=31.1420,
        longitude=121.6570,
        open_time="09:00-20:00（具体以官网为准）",
        suggested_duration="1-2天",
        rating=4.5,
        category="主题公园",
        cost=475.0,
        food_description="园区内有特色主题餐厅，如皇家宴会厅、部落丰盛堂，提供迪士尼主题美食"
    ),
    Attraction(
        id="attr_006",
        name="九寨沟",
        address="四川省阿坝藏族羌族自治州九寨沟县",
        latitude=33.1020,
        longitude=103.9180,
        open_time="07:30-17:00（旺季08:00开放）",
        suggested_duration="1-2天",
        rating=4.8,
        category="自然风光",
        cost=169.0,
        food_description="藏式牦牛肉、青稞酒、酥油茶是特色，可品尝正宗藏族风味"
    ),
    Attraction(
        id="attr_007",
        name="秦始皇兵马俑博物馆",
        address="陕西省西安市临潼区秦始皇帝陵博物院",
        latitude=34.3840,
        longitude=109.2785,
        open_time="08:30-18:00（旺季08:00开放）",
        suggested_duration="3-4小时",
        rating=4.7,
        category="博物馆",
        cost=120.0,
        food_description="临潼石榴、biangbiang面、肉夹馍是当地特色美食"
    ),
    Attraction(
        id="attr_008",
        name="黄山",
        address="安徽省黄山市黄山区汤口镇",
        latitude=30.1280,
        longitude=118.1590,
        open_time="06:30-17:30（具体因季节调整）",
        suggested_duration="1-2天",
        rating=4.7,
        category="自然风光",
        cost=230.0,
        food_description="黄山毛峰茶、臭鳜鱼、石耳炒蛋是当地名菜，景区内有农家乐提供山珍"
    ),
    Attraction(
        id="attr_009",
        name="丽江古城",
        address="云南省丽江市古城区",
        latitude=26.8720,
        longitude=100.2330,
        open_time="全天开放（部分景点有开放时间）",
        suggested_duration="2-3天",
        rating=4.5,
        category="历史古迹",
        cost=50.0,
        food_description="腊排骨火锅、鸡豆凉粉、纳西烤鱼是特色美食，古城内有众多小吃街"
    ),
    Attraction(
        id="attr_010",
        name="颐和园",
        address="北京市海淀区新建宫门路19号",
        latitude=39.9995,
        longitude=116.2741,
        open_time="06:30-19:00（旺季），07:00-17:00（淡季）",
        suggested_duration="3-4小时",
        rating=4.7,
        category="历史古迹",
        cost=30.0,
        food_description="北宫门外有老北京炸酱面馆，昆明湖畔有御膳茶点可品尝"
    ),
    Attraction(
        id="attr_011",
        name="鼓浪屿",
        address="福建省厦门市思明区鼓浪屿",
        latitude=24.4467,
        longitude=118.0664,
        open_time="全天开放（岛上景点各有开放时间）",
        suggested_duration="1-2天",
        rating=4.6,
        category="历史古迹",
        cost=0.0,
        food_description="沙茶面、海蛎煎、叶氏麻糍是必尝美食，龙头路是美食小吃集中地"
    ),
    Attraction(
        id="attr_012",
        name="上海野生动物园",
        address="上海市浦东新区宣桥镇南六公路178号",
        latitude=31.0486,
        longitude=121.7151,
        open_time="09:00-17:00",
        suggested_duration="4-6小时",
        rating=4.4,
        category="动物园",
        cost=165.0,
        food_description="园区内有快餐服务，周边宣桥镇有农家菜馆"
    ),
    Attraction(
        id="attr_013",
        name="北京动物园",
        address="北京市西城区西直门外大街137号",
        latitude=39.9368,
        longitude=116.3414,
        open_time="07:30-18:00（旺季）",
        suggested_duration="3-4小时",
        rating=4.3,
        category="动物园",
        cost=15.0,
        food_description="西直门外大街周边有众多餐厅，海洋馆内有海洋主题餐厅"
    ),
    Attraction(
        id="attr_014",
        name="上海科技馆",
        address="上海市浦东新区世纪大道2000号",
        latitude=31.2212,
        longitude=121.5446,
        open_time="09:00-17:00（周一闭馆）",
        suggested_duration="3-4小时",
        rating=4.5,
        category="博物馆",
        cost=45.0,
        food_description="馆内有主题餐厅，提供简餐和咖啡"
    ),
    Attraction(
        id="attr_015",
        name="成都大熊猫繁育研究基地",
        address="四川省成都市成华区外北熊猫大道1375号",
        latitude=30.7364,
        longitude=104.1445,
        open_time="07:30-18:00",
        suggested_duration="3-4小时",
        rating=4.7,
        category="动物园",
        cost=55.0,
        food_description="基地内有咖啡厅提供熊猫主题甜点，周边有正宗川菜馆"
    ),
    Attraction(
        id="attr_016",
        name="欢乐谷",
        address="北京市朝阳区东四环小武基北路",
        latitude=39.8768,
        longitude=116.4785,
        open_time="09:00-22:00（旺季）",
        suggested_duration="1天",
        rating=4.3,
        category="游乐园",
        cost=299.0,
        food_description="园区内有多个主题餐厅，提供中西式快餐"
    ),
    Attraction(
        id="attr_017",
        name="苏州园林（拙政园）",
        address="江苏省苏州市姑苏区东北街178号",
        latitude=31.3236,
        longitude=120.6283,
        open_time="07:30-17:30（旺季延长）",
        suggested_duration="2-3小时",
        rating=4.6,
        category="历史古迹",
        cost=90.0,
        food_description="苏州糕团、松鼠桂鱼、响油鳝糊是当地特色，平江路历史街区美食众多"
    ),
    Attraction(
        id="attr_018",
        name="桂林山水",
        address="广西壮族自治区桂林市",
        latitude=25.2730,
        longitude=110.2900,
        open_time="全天开放（游船项目有运营时间）",
        suggested_duration="2-3天",
        rating=4.8,
        category="自然风光",
        cost=210.0,
        food_description="桂林米粉、阳朔啤酒鱼、荔浦芋扣肉是必尝美食"
    ),
    Attraction(
        id="attr_019",
        name="青海湖",
        address="青海省海南藏族自治州共和县",
        latitude=36.9980,
        longitude=99.6360,
        open_time="全天开放（各景点开放时间不同）",
        suggested_duration="1-2天",
        rating=4.7,
        category="自然风光",
        cost=0.0,
        food_description="手抓羊肉、酥油茶、牦牛酸奶是藏族特色美食"
    ),
    Attraction(
        id="attr_020",
        name="长隆野生动物世界",
        address="广东省广州市番禺区大石镇",
        latitude=22.9680,
        longitude=113.3350,
        open_time="09:30-18:00",
        suggested_duration="1天",
        rating=4.6,
        category="动物园",
        cost=295.0,
        food_description="园区内有熊猫餐厅、长颈鹿主题餐厅等特色餐厅"
    )
]


class AttractionStore:
    """景点数据存储类"""

    def __init__(self):
        self._attractions: Dict[str, Attraction] = {
            attr.id: attr for attr in ATTACTIONS_DATA
        }

    def get_all(self) -> List[Attraction]:
        """获取所有景点"""
        return list(self._attractions.values())

    def get_by_id(self, attraction_id: str) -> Optional[Attraction]:
        """根据ID获取景点"""
        return self._attractions.get(attraction_id)

    def get_by_name(self, name: str) -> Optional[Attraction]:
        """根据名称获取景点（模糊匹配）"""
        for attr in self._attractions.values():
            if name in attr.name or attr.name in name:
                return attr
        return None

    def filter_by_category(self, category: str) -> List[Attraction]:
        """根据分类筛选景点"""
        return [
            attr for attr in self._attractions.values()
            if category in attr.category
        ]

    def filter_by_rating(self, min_rating: float) -> List[Attraction]:
        """根据最低评分筛选"""
        return [
            attr for attr in self._attractions.values()
            if attr.rating >= min_rating
        ]

    def filter_by_cost(self, max_cost: float) -> List[Attraction]:
        """根据最高费用筛选"""
        return [
            attr for attr in self._attractions.values()
            if attr.cost <= max_cost
        ]

    def filter_by_duration(self, duration: str) -> List[Attraction]:
        """根据游玩时间筛选"""
        result = []
        for attr in self._attractions.values():
            # 解析游玩时间
            if "1天" in attr.suggested_duration:
                if "1天" in duration or "1天" in duration:
                    result.append(attr)
            elif "2-3天" in attr.suggested_duration:
                if "2-3天" in duration or "多天" in duration:
                    result.append(attr)
            elif "半天" in attr.suggested_duration:
                if "半天" in duration:
                    result.append(attr)
            elif "3-4小时" in attr.suggested_duration:
                if "3-4小时" in duration or "半天" in duration:
                    result.append(attr)
        return result

    def search(self, query: str) -> List[Attraction]:
        """全文搜索景点"""
        query_lower = query.lower()
        result = []
        for attr in self._attractions.values():
            if (query_lower in attr.name.lower() or
                query_lower in attr.category.lower() or
                query_lower in attr.address.lower() or
                query_lower in attr.food_description.lower()):
                result.append(attr)
        return result

    def add_attraction(self, attraction: Attraction) -> str:
        """模拟添加景点（仅返回操作日志）"""
        log = f"[管理员操作] 添加景点: ID={attraction.id}, 名称={attraction.name}"
        return log

    def update_attraction(self, attraction_id: str, updates: Dict) -> str:
        """模拟更新景点（仅返回操作日志）"""
        log = f"[管理员操作] 更新景点: ID={attraction_id}, 更新字段={list(updates.keys())}"
        return log

    def delete_attraction(self, attraction_id: str) -> str:
        """模拟删除景点（仅返回操作日志）"""
        log = f"[管理员操作] 删除景点: ID={attraction_id}"
        return log


# 全局单例
attraction_store = AttractionStore()
