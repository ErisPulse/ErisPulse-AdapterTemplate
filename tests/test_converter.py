"""转换器离线单元测试：纯内存事件转换，不触网。"""

from PlatformAdapter import PlatformAdapterConverter


def _raw_message(**overrides) -> dict:
    raw = {
        "type": "message",
        "event_id": "e1",
        "timestamp": 100.0,
        "bot_id": 9,
        "message_id": 1,
        "sender_id": 42,
        "content": "hi",
    }
    raw.update(overrides)
    return raw


def test_group_message_conversion():
    converter = PlatformAdapterConverter()
    event = converter.convert(_raw_message(group_id=7))
    assert event["type"] == "message"
    assert event["detail_type"] == "group"
    assert event["group_id"] == "7"
    assert event["user_id"] == "42"
    assert event["message_id"] == "1"
    assert event["message"] == [{"type": "text", "data": {"text": "hi"}}]
    assert event["alt_message"] == "hi"
    assert event["platform"] == "platform"
    assert event["id"] == "e1"
    assert event["time"] == 100.0
    assert event["self"] == {"platform": "platform", "user_id": "9"}


def test_private_message_conversion():
    converter = PlatformAdapterConverter()
    event = converter.convert(_raw_message())
    assert event["detail_type"] == "private"
    assert "group_id" not in event


def test_raw_payload_preserved():
    converter = PlatformAdapterConverter()
    raw = _raw_message(group_id=7, extra={"k": 1})
    event = converter.convert(raw)
    assert event["platform_raw"] == raw
    assert event["platform_raw_type"] == "message"


def test_notification_conversion():
    converter = PlatformAdapterConverter()
    event = converter.convert({"type": "notification"})
    assert event["type"] == "notice"
    assert event["detail_type"] == "notify"


def test_unrecognized_events_return_none():
    converter = PlatformAdapterConverter()
    assert converter.convert({"type": "unknown"}) is None
    assert converter.convert({}) is None
    assert converter.convert("not-a-dict") is None
    assert converter.convert(None) is None
