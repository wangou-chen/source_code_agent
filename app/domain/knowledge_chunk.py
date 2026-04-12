class KnowledgeChunk:
    """
    AF：不可变的文档块
    RI：
        1. content 非空字符串
        2. metadata 必须是字典
    """
    def __init__(self, content: str, metadata=None):
        self._content = content.strip()
        self._metadata = metadata or {}
        self._check_rep()

    def _check_rep(self):
        assert isinstance(self._content, str) and len(self._content) > 0
        assert isinstance(self._metadata, dict)

    @property
    def content(self):
        return self._content

    @property
    def metadata(self):
        return self._metadata.copy()