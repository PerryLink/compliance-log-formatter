"""核心功能测试"""

import json
import logging
from compliance_log_formatter.core import ComplianceFormatter, ComplianceLogger


def test_compliance_formatter_with_all_fields():
    """测试包含所有必需字段的日志格式化"""
    logger = logging.getLogger("test")
    handler = logging.StreamHandler()
    handler.setFormatter(ComplianceFormatter())

    record = logging.LogRecord(
        name="test",
        level=logging.INFO,
        pathname="",
        lineno=0,
        msg="测试消息",
        args=(),
        exc_info=None
    )

    record.user_id = "user123"
    record.ip = "192.168.1.1"
    record.resource_id = "test_resource"
    record.action = "test_action"
    record.result = "success"

    formatter = ComplianceFormatter()
    output = formatter.format(record)

    log_data = json.loads(output)
    assert log_data["user_id"] == "user123"
    assert log_data["ip"] == "192.168.1.1"
    assert log_data["resource_id"] == "test_resource"
    assert log_data["action"] == "test_action"
    assert log_data["result"] == "success"
    assert "timestamp" in log_data


def test_compliance_formatter_missing_fields():
    """测试缺少必需字段时的错误处理"""
    record = logging.LogRecord(
        name="test",
        level=logging.INFO,
        pathname="",
        lineno=0,
        msg="测试消息",
        args=(),
        exc_info=None
    )

    formatter = ComplianceFormatter()
    output = formatter.format(record)

    log_data = json.loads(output)
    assert "error" in log_data
    assert "missing_fields" in log_data


def test_compliance_logger():
    """测试ComplianceLogger便捷类"""
    logger = ComplianceLogger("test")

    # 这个测试只验证不会抛出异常
    logger.log(
        message="测试日志",
        user_id="user123",
        ip="192.168.1.1",
        resource_id="test_resource",
        action="test",
        result="success"
    )
