from typing import Dict, Any, Optional, List, Union, AsyncGenerator
from app.providers.base import ModelProvider

class DeepSeekProvider(ModelProvider):
    # ------------- 必须实现的属性 -------------
    @property
    def provider_id(self) -> str:
        return "deepseek"

    @property
    def provider_name(self) -> str:
        return "DeepSeek"

    @property
    def description(self) -> str:
        return "深度求索大模型服务"

    @property
    def icon(self) -> Optional[str]:
        return "/assets/model/deepseek.svg"

    @property
    def default_base_url(self) -> Optional[str]:
        return "https://api.deepseek.com"

    @property
    def supported_model_types(self) -> List[str]:
        return ["chat", "completion", "embedding"]

    @property
    def features(self) -> List[str]:
        return ["chat", "completion", "embedding"]

    # ------------- 必须实现的方法 -------------
    async def test_connection(self, api_key: str, base_url: Optional[str] = None) -> Dict[str, Any]:
        return {"status": "success", "message": "连接成功"}

    async def chat_completion(
        self, 
        api_key: str, 
        messages: List[Dict[str, str]], 
        model: str, 
        temperature: float = 0.7,
        max_tokens: Optional[int] = None,
        base_url: Optional[str] = None,
        stream: bool = False,** kwargs
    ) -> Union[Dict[str, Any], AsyncGenerator[Dict[str, Any], None]]:
        return {
            "role": "assistant",
            "content": "DeepSeek 模型返回测试消息"
        }

    async def text_completion(
        self,
        api_key: str,
        prompt: str,
        model: str,
        temperature: float = 0.7,
        max_tokens: Optional[int] = None,
        base_url: Optional[str] = None,
        stream: bool = False,** kwargs
    ) -> Union[Dict[str, Any], AsyncGenerator[Dict[str, Any], None]]:
        return await self.chat_completion(
            api_key=api_key,
            messages=[{"role": "user", "content": prompt}],
            model=model,
            temperature=temperature,
            max_tokens=max_tokens,
            base_url=base_url,
            stream=stream,** kwargs
        )

    async def embedding(
        self,
        api_key: str,
        text: Union[str, List[str]],
        model: str,
        base_url: Optional[str] = None,** kwargs
    ) -> Dict[str, Any]:
        return {"embedding": [0.0] * 1024}