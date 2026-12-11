import asyncio
from dataclasses import dataclass, field
from typing import ClassVar

from ErisPulse import BaseAdapter, BaseConfig, BaseI18n, I18nKey, RequestDSL, SendDSL


class PlatformAdapter(BaseAdapter):
    """PlatformAdapter 适配器骨架。

    框架契约：
    - ConfigClass（BaseConfig 子类，@dataclass）声明后框架自动加载/生成配置
    - I18nClass（BaseI18n 子类）声明后翻译键自动注册到 i18n 系统
    - At/AtAll/Reply 由 SendDSL 基类内置
    - emit_meta() 发送 meta 事件；make_response()/make_error() 构造标准化响应
    - _resolve_account() 解析多账户
    - Api 内部类提供 OneBot12 标准动作（get_user_info / get_group_list 等）
    """

    # 依赖声明（2.8.0+）：depends 缺失时跳过启动；
    # optional_modules 就绪/丢失时触发 on_dependency_ready/lost 回调
    # depends = {"adapters": ["onebot11"], "modules": []}
    # optional_modules = ["TranslateEngine"]
    depends: ClassVar[dict] = {}
    optional_modules: ClassVar[list] = []

    # 声明所需最低 SDK 版本：不满足时框架在加载期明确报错并跳过本适配器（可选）
    min_sdk_version = "2.10.0"

    # 全局配置类以嵌套类形式声明（需 @dataclass 装饰），框架自动识别 ConfigClass
    @dataclass
    class ConfigClass(BaseConfig):
        """PlatformAdapter 全局配置"""

        api_endpoint: str = field(
            default="https://api.example.com",
            metadata={
                "description": {"i18n": "PlatformAdapter.api_endpoint", "default": "API 地址"},
                "required": False,
                "ui": {"widget": "text", "group": "connection", "order": 1},
            },
        )
        mode: str = field(
            default="server",
            metadata={
                "description": {"i18n": "PlatformAdapter.mode", "default": "运行模式（server 或 client）"},
                "required": False,
                "ui": {
                    "widget": "select",
                    "group": "connection",
                    "order": 2,
                    "options": [
                        {"label": "服务器模式", "value": "server"},
                        {"label": "客户端模式", "value": "client"},
                    ],
                },
            },
        )
        token: str = field(
            default="",
            metadata={
                "description": {"i18n": "PlatformAdapter.token", "default": "平台 Token"},
                "required": True,
                "secret": True,
                "ui": {"widget": "password", "group": "basic", "order": 3},
            },
        )
        # example 字段：不写入 config.toml，仅记录在 config.full.example；
        # 复制到 config.toml 后生效
        request_timeout: int = field(
            default=30,
            metadata={"example": True, "min": 1, "max": 300},
        )

    # 翻译键集合以嵌套类形式声明，框架自动识别 I18nClass 并注册到 i18n 系统
    class I18nClass(BaseI18n):
        """PlatformAdapter 翻译键声明"""

        api_endpoint: I18nKey = I18nKey(
            default="API Endpoint",
            zh_CN="API 地址",
            en="API Endpoint",
            ja="APIアドレス",
            ru="API адрес",
            zh_TW="API 位址",
        )
        mode: I18nKey = I18nKey(
            default="Run mode (server or client)",
            zh_CN="运行模式（server 或 client）",
            en="Run mode (server or client)",
            ja="実行モード（server または client）",
            ru="Режим работы (server или client)",
            zh_TW="執行模式（server 或 client）",
        )
        token: I18nKey = I18nKey(
            default="Platform Token",
            zh_CN="平台 Token",
            en="Platform Token",
            ja="プラットフォームトークン",
            ru="Токен платформы",
            zh_TW="平台權杖",
        )

    # 多账户配置类以嵌套类形式声明（多账户时取消注释）
    # @dataclass
    # class AccountConfigClass(BotAccountConfig):
    #     """PlatformAdapter 多账户配置（可选）"""
    #     bot_id: str = field(
    #         default="",
    #         metadata={"description": "Bot ID", "required": True,
    #                   "ui": {"widget": "text", "group": "basic", "order": 1}},
    #     )
    #     bot_token: str = field(
    #         default="",
    #         metadata={"description": "Bot Token", "required": True, "secret": True,
    #                   "ui": {"widget": "password", "group": "basic", "order": 2}},
    #     )

    def on_config_update(self, old_config, new_config):
        """配置热更新回调。

        :param old_config: [dict] 更新前配置。
        :param new_config: [dict] 更新后配置。
        :return: [None] 无返回值。
        """
        self.logger.info("适配器配置已更新")
        if old_config:
            self.logger.info(f"旧配置: {old_config}")
        self.logger.info(f"新配置: {new_config}")

    class Request(RequestDSL):
        """请求操作 DSL。

        可用属性：
        - self._request_id: 请求 ID
        - self._account_id: Bot 账号
        - self._adapter: 适配器实例（可调用 call_api）
        """

        async def _do_accept(self, **kwargs):
            """同意请求。

            :param kwargs: 透传给 call_api 的附加参数。
            :return: [dict] 标准化响应。
            """
            result = await self._adapter.call_api(
                endpoint="/set_request",
                request_id=self._request_id,
                account_id=self.request_context.get("account_id"),
                approve=True,
                **kwargs,
            )
            return self._adapter.make_response(
                data=result,
                message=result.get("message", ""),
            )

        async def _do_reject(self, **kwargs):
            """拒绝请求。

            :param kwargs: 透传给 call_api 的附加参数。
            :return: [dict] 标准化响应。
            """
            result = await self._adapter.call_api(
                endpoint="/set_request",
                request_id=self._request_id,
                account_id=self.request_context.get("account_id"),
                approve=False,
                **kwargs,
            )
            return self._adapter.make_response(
                data=result,
                message=result.get("message", ""),
            )

    class Api(BaseAdapter.Api):
        """OneBot12 标准动作 DSL。

        默认实现委托 call_api；覆盖单个方法可映射到平台原生 API。
        平台扩展动作经 call("prefix.action", **params) 调用。
        """

        async def get_user_info(self, user_id: str) -> dict:
            """获取用户信息（覆盖示例）。

            :param user_id: [str] 用户标识。
            :return: [dict] OneBot12 标准字段的用户信息。
            """
            return await self._adapter.call_api(
                "get_user_info",
                user_id=user_id,
                account_id=self._account_id,
            )

    class Send(SendDSL):
        """消息发送 DSL。

        At/AtAll/Reply 由框架基类处理；Text/Image/Voice/Video/File/Location
        从 SendDSL 基类继承，默认委托 Raw_ob12。
        self._apply_modifiers(message) 合并修饰器到消息段；
        self.send_context 为发送上下文字典。
        """

        def Raw_ob12(self, message, **kwargs):
            """发送 OneBot12 格式消息（必须实现）。

            :param message: [list] OneBot12 消息段列表。
            :param kwargs: 透传给 call_api 的附加参数。
            :return: [asyncio.Task] 发送任务。
            """

            async def _do_send():
                segments = self._apply_modifiers(message)
                return await self._adapter.call_api(
                    endpoint="/send_message",
                    message=segments,
                    **self.send_context,
                    **kwargs,
                )

            return asyncio.create_task(_do_send())

        # 平台特有发送方法（event.supports() / available_methods() 识别）
        def Sticker(self, sticker_id: str):
            """发送平台特有贴纸。

            :param sticker_id: [str] 贴纸标识。
            :return: [asyncio.Task] 发送任务。
            """
            return self.Raw_ob12([{"type": "sticker", "data": {"id": sticker_id}}])

        def Example(self, text: str):
            """发送示例消息（委托基类实现）。

            :param text: [str] 文本内容。
            :return: [asyncio.Task] 发送任务。
            """
            return super().Example(text)

    async def call_api(self, endpoint: str, **params):
        """调用平台 API。

        :param endpoint: [str] 平台 API 端点。
        :param params: 平台 API 参数。
        :return: [dict] make_response / make_error 标准化响应。
        """
        try:
            raise NotImplementedError(f"需要实现平台特定的API调用: {endpoint}")
        except Exception as e:
            return self.make_error(message=str(e))

    async def start(self):
        """启动适配器。

        :return: [None] 无返回值。
        """
        cfg = self.cfg
        self.logger.info(f"启动PlatformAdapter，配置模式: {cfg.mode}")

        # 连接登记（2.10+）：router.ws(...) 与 client.ws_connect(url) 的连接
        # 自动登记进 ErisPulse.connections（owner=本适配器名），适配器停止时框架统一关闭；
        # websocket.join_group("bot:xxx") 后可被 connections.broadcast 定向推送
        # Bot 上线：await self.emit_meta("connect", "bot_id_here", user_name="MyBot")

        raise NotImplementedError("需要实现适配器启动逻辑")

    async def shutdown(self):
        """关闭适配器。

        :return: [None] 无返回值。
        """
        self.logger.info("关闭PlatformAdapter")

        # Bot 下线：await self.emit_meta("disconnect", "bot_id_here")

        raise NotImplementedError("需要实现适配器关闭逻辑")
