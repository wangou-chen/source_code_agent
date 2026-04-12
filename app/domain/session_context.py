import copy
from typing import List, Dict

class SessionContext:
    """
    AF(抽象函数):
        代表一次智能体对话的短期记忆上下文，封装历史消息列表，保护内部状态不被非法修改。
    RI(表示不变量):
        1. _messages 必须是列表，且消息数量不超过 50 条
        2. 每条消息必须包含 'role' 和 'content'
        3. role 只能是 ['user', 'assistant', 'system']
    """

    def __init__(self, initial_messages: List[Dict] = None):
        # 防御：深拷贝，不保存外部引用
        self._messages: List[Dict] = copy.deepcopy(initial_messages or [])
        self._check_rep()

    def add_message(self, message: Dict) -> None:
        """添加消息：深拷贝 + 校验 RI"""
        msg_copy = copy.deepcopy(message)
        self._messages.append(msg_copy)
        self._check_rep()

    def get_messages(self) -> List[Dict]:
        """获取消息：返回深拷贝，绝不暴露内部引用"""
        return copy.deepcopy(self._messages)

    def _check_rep(self):
        """表示不变量检查，所有修改操作后自动调用"""
        # 规则1：消息不超过50条
        assert len(self._messages) <= 50, "消息数量不能超过50条"

        # 规则2、3：消息结构与角色合法性
        valid_roles = {"user", "assistant", "system"}
        for msg in self._messages:
            assert "role" in msg and "content" in msg, "消息必须包含 role 和 content"
            assert msg["role"] in valid_roles, f"无效角色：{msg['role']}，必须是 {valid_roles}"

    def __len__(self):
        return len(self._messages)