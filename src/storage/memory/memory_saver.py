"""
记忆管理组件 - 本地版本
使用 langgraph 的 MemorySaver 实现内存存储
"""

from langgraph.checkpoint.memory import MemorySaver
from typing import Optional

# 全局 checkpointer 实例（单例）
_checkpointer: Optional[MemorySaver] = None


def get_memory_saver() -> MemorySaver:
    """
    获取记忆管理器实例（单例模式）
    
    Returns:
        MemorySaver: 记忆管理器实例，用于保存对话历史
    """
    global _checkpointer
    if _checkpointer is None:
        _checkpointer = MemorySaver()
    return _checkpointer
