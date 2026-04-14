"""工具函数和验证"""

from typing import Tuple

from jsonschema import validate, ValidationError

# 合规日志JSON Schema
COMPLIANCE_SCHEMA = {
    "type": "object",
    "required": ["timestamp", "user_id", "ip", "resource_id", "action", "result", "level", "message"],
    "properties": {
        "timestamp": {
            "type": "string",
            "pattern": r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d+)?Z$"
        },
        "user_id": {"type": "string", "minLength": 1},
        "ip": {"type": "string", "pattern": r"^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$"},
        "resource_id": {"type": "string", "minLength": 1},
        "action": {"type": "string", "minLength": 1},
        "result": {"type": "string", "enum": ["success", "failure", "pending"]},
        "level": {"type": "string", "enum": ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]},
        "message": {"type": "string"}
    }
}


def validate_log_entry(log_data: dict) -> Tuple[bool, str]:
    """
    验证日志条目是否符合合规要求

    返回: (是否有效, 错误消息)
    """
    try:
        validate(instance=log_data, schema=COMPLIANCE_SCHEMA)
        return True, ""
    except ValidationError as e:
        return False, str(e.message)
