"""使用示例"""

from compliance_log_formatter import ComplianceLogger

# 创建合规日志记录器
logger = ComplianceLogger("my_app")

# 记录用户登录
logger.log(
    message="用户登录成功",
    user_id="user123",
    ip="192.168.1.100",
    resource_id="auth_service",
    action="login",
    result="success"
)

# 记录数据查询
logger.log(
    message="查询用户数据",
    user_id="user123",
    ip="192.168.1.100",
    resource_id="user_database",
    action="query",
    result="success"
)

# 记录失败操作
logger.log(
    message="删除文件失败:权限不足",
    user_id="user456",
    ip="192.168.1.200",
    resource_id="file_system",
    action="delete",
    result="failure",
    level="ERROR",
    error_code="PERMISSION_DENIED"
)

# 记录管理员操作
logger.log(
    message="修改系统配置",
    user_id="admin001",
    ip="192.168.1.50",
    resource_id="system_config",
    action="update",
    result="success",
    level="WARNING",
    config_key="max_connections",
    old_value="100",
    new_value="200"
)
