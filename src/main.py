#!/usr/bin/env python3
"""
景点智能体 - 本地交互式命令行客户端
无 Coze 平台依赖
"""

import os
import sys
from pathlib import Path
import argparse

# 设置项目根目录
PROJECT_ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

# 尝试加载 .env 文件（如果存在且 python-dotenv 已安装）
try:
    from dotenv import load_dotenv
    env_path = PROJECT_ROOT / ".env"
    if env_path.exists():
        load_dotenv(env_path)
except ImportError:
    # 如果 python-dotenv 未安装，跳过加载，使用系统环境变量
    pass


def print_banner():
    """打印欢迎信息"""
    print("=" * 60)
    print("🗺️  纯景点信息智能体 - 本地版")
    print("=" * 60)
    print()


def check_environment():
    """检查环境变量配置"""
    print("📋 检查环境变量配置...")
    
    # 检查工作目录
    workspace_path = os.getenv("COZE_WORKSPACE_PATH")
    if not workspace_path:
        workspace_path = str(PROJECT_ROOT)
        os.environ["COZE_WORKSPACE_PATH"] = workspace_path
        print(f"   ✅ COZE_WORKSPACE_PATH: {workspace_path} (自动设置)")
    else:
        print(f"   ✅ COZE_WORKSPACE_PATH: {workspace_path}")
    
    # 检查 API Key
    api_key = os.getenv("COZE_WORKLOAD_IDENTITY_API_KEY")
    if not api_key:
        print("   ❌ COZE_WORKLOAD_IDENTITY_API_KEY: 未设置")
        return False
    else:
        print(f"   ✅ COZE_WORKLOAD_IDENTITY_API_KEY: 已设置")
    
    # 检查 Base URL
    base_url = os.getenv("COZE_INTEGRATION_MODEL_BASE_URL")
    if not base_url:
        base_url = "https://ark.cn-beijing.volces.com/api/v3"
        os.environ["COZE_INTEGRATION_MODEL_BASE_URL"] = base_url
        print(f"   ✅ COZE_INTEGRATION_MODEL_BASE_URL: {base_url} (默认)")
    else:
        print(f"   ✅ COZE_INTEGRATION_MODEL_BASE_URL: {base_url}")
    
    print()
    return True


def run_interactive():
    """运行交互模式"""
    print("🚀 启动交互式对话...")
    print("📝 使用说明：")
    print("   - 输入景点相关问题，获取推荐、查询、比较服务")
    print("   - 输入 quit 或 exit 退出程序")
    print("   - 输入 help 查看帮助")
    print("   - 输入 clear 清屏")
    print()
    
    try:
        from agents.agent import build_agent
        
        print("⏳ 正在初始化 Agent...")
        agent = build_agent()
        print("✅ Agent 初始化成功！\n")
        
        config = {"configurable": {"thread_id": "cli-session"}}
        
        while True:
            try:
                user_input = input("你: ").strip()
                
                if user_input.lower() in ['quit', 'exit', 'q']:
                    print("\n👋 再见！感谢使用景点智能体！")
                    break
                
                if user_input.lower() in ['help', 'h']:
                    print_help()
                    continue
                
                if user_input.lower() in ['clear', 'cls']:
                    os.system('cls' if os.name == 'nt' else 'clear')
                    print_banner()
                    continue
                
                if not user_input:
                    continue
                
                # 调用 Agent
                print("\n⏳ Agent 正在思考...\n")
                
                for event in agent.stream(
                    {"messages": [{"role": "user", "content": user_input}]},
                    config
                ):
                    if "agent" in event:
                        for message in event["agent"]["messages"]:
                            if hasattr(message, "content") and message.content:
                                print(f"智能体: {message.content}\n")
                    elif "tools" in event:
                        for message in event["tools"]["messages"]:
                            if hasattr(message, "content") and message.content:
                                print(f"工具: {message.content}\n")
                
            except KeyboardInterrupt:
                print("\n\n👋 再见！")
                break
            except Exception as e:
                print(f"\n❌ 错误: {str(e)}\n")
                
    except Exception as e:
        print(f"\n❌ 初始化 Agent 失败: {str(e)}")
        print("\n💡 提示：请确保已正确配置环境变量：")
        print("   set COZE_WORKLOAD_IDENTITY_API_KEY=你的豆包API密钥")


def run_test():
    """运行测试模式"""
    print("🧪 运行测试模式...\n")
    
    test_queries = [
        "推荐一些自然风光的景点",
        "查询故宫博物院的详细信息",
        "比较故宫和长城的景点"
    ]
    
    try:
        from agents.agent import build_agent
        
        print("⏳ 正在初始化 Agent...")
        agent = build_agent()
        print("✅ Agent 初始化成功！\n")
        
        config = {"configurable": {"thread_id": "test-session"}}
        
        for i, query in enumerate(test_queries, 1):
            print(f"\n{'='*60}")
            print(f"测试 {i}/{len(test_queries)}: {query}")
            print('='*60)
            
            try:
                for event in agent.stream(
                    {"messages": [{"role": "user", "content": query}]},
                    config
                ):
                    if "agent" in event:
                        for message in event["agent"]["messages"]:
                            if hasattr(message, "content") and message.content:
                                print(f"\n结果:\n{message.content}\n")
            except Exception as e:
                print(f"❌ 测试失败: {str(e)}")
        
        print("\n✅ 测试完成！")
        
    except Exception as e:
        print(f"\n❌ 初始化 Agent 失败: {str(e)}")


def run_single_message(message: str):
    """运行单条消息模式"""
    print(f"💬 处理消息: {message}\n")
    
    try:
        from agents.agent import build_agent
        
        print("⏳ 正在初始化 Agent...")
        agent = build_agent()
        print("✅ Agent 初始化成功！\n")
        
        config = {"configurable": {"thread_id": "single-message"}}
        
        for event in agent.stream(
            {"messages": [{"role": "user", "content": message}]},
            config
        ):
            if "agent" in event:
                for msg in event["agent"]["messages"]:
                    if hasattr(msg, "content") and msg.content:
                        print(msg.content)
        
    except Exception as e:
        print(f"\n❌ 错误: {str(e)}")


def print_help():
    """打印帮助信息"""
    print("""
📖 可用命令：
   景点推荐：
   - '推荐自然风光的景点'
   - '推荐评分4.5以上的景点'
   - '推荐预算200元以内的景点'
   
   景点查询：
   - '查询故宫博物院'
   - '查询杭州西湖'
   
   景点比较：
   - '比较故宫和长城'
   - '比较故宫、颐和园、西湖'
   
   高德地图：
   - '搜索故宫附近的景点'
   - '将地址转换为坐标'
   - '计算故宫到天安门的距离'
   
   用户管理：
   - '设置偏好：喜欢博物馆，预算200元'
   - '提交反馈：5星好评'
   - '我是admin，密码admin123'
   
   系统命令：
   - help / h - 显示此帮助
   - clear / cls - 清屏
   - quit / exit / q - 退出程序
""")


def main():
    """主函数"""
    parser = argparse.ArgumentParser(description='纯景点信息智能体 - 本地版')
    parser.add_argument('--test', action='store_true', help='运行测试模式')
    parser.add_argument('-m', '--message', type=str, help='处理单条消息')
    args = parser.parse_args()
    
    print_banner()
    
    # 检查环境变量
    if not check_environment():
        print("⚠️  环境变量未配置完整，部分功能可能无法使用\n")
    
    if args.test:
        run_test()
    elif args.message:
        run_single_message(args.message)
    else:
        run_interactive()


if __name__ == "__main__":
    main()
