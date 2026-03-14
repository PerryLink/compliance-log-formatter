"""核心格式化器实现"""

import json
import logging
from datetime import datetime, timezone
from typing import Any, Dict


class ComplianceFormatter(logging.Formatter):
    """
    合规日志格式化器

    强制输出包含以下字段的标准化JSON:
    - timestamp: 操作时间 (When)
    - user_id: 操作人ID (Who)
    - ip: 操作IP地址 (Who)
    - resource_id: 资源ID (What)
    - action: 操作动作 (What)
    - result: 操作结果 (Result)
    - level: 日志级别
    - message: 日志消息
    """

    REQUIRED_FIELDS = ["user_id", "ip", "resource_id", "action", "result"]

    def format(self, record: logging.LogRecord) -> str:
        """格式化日志记录为合规JSON"""

        # 验证必需字段
        missing_fields = []
        for field in self.REQUIRED_FIELDS:
            if not hasattr(record, field):
                missing_fields.append(field)

        if missing_fields:
            return json.dumps({
                "error": "Missing required compliance fields",
                "missing_fields": missing_fields,
                "message": record.getMessage(),
                "level": record.levelname
            }, ensure_ascii=False)

        # 构建合规日志
        timestamp = datetime.fromtimestamp(
            record.created, tz=timezone.utc
        ).isoformat().replace("+00:00", "Z")
        log_entry = {
            "timestamp": timestamp,
            "user_id": getattr(record, "user_id"),
            "ip": getattr(record, "ip"),
            "resource_id": getattr(record, "resource_id"),
            "action": getattr(record, "action"),
            "result": getattr(record, "result"),
            "level": record.levelname,
            "message": record.getMessage()
        }

        # 添加可选字段
        if hasattr(record, "extra_data"):
            log_entry["extra"] = record.extra_data

        return json.dumps(log_entry, ensure_ascii=False)


class ComplianceLogger:
    """便捷的合规日志记录器包装类"""

    def __init__(self, name: str = "compliance"):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(logging.INFO)

        if not any(
            isinstance(handler.formatter, ComplianceFormatter)
            for handler in self.logger.handlers
        ):
            handler = logging.StreamHandler()
            handler.setFormatter(ComplianceFormatter())
            self.logger.addHandler(handler)

    def log(self, message: str, user_id: str, ip: str, resource_id: str,
            action: str, result: str, level: str = "INFO", **kwargs):
        """记录合规日志"""
        extra = {
            "user_id": user_id,
            "ip": ip,
            "resource_id": resource_id,
            "action": action,
            "result": result
        }

        if kwargs:
            extra["extra_data"] = kwargs

        log_level = getattr(logging, level.upper(), logging.INFO)
        self.logger.log(log_level, message, extra=extra)
