"""命令行接口"""

import click
import logging
import sys
from rich.console import Console
from rich.panel import Panel
from rich.syntax import Syntax
from .core import ComplianceFormatter, ComplianceLogger

# 修复Windows控制台编码问题
console = Console(force_terminal=True, legacy_windows=False)


@click.command()
@click.option('--demo', is_flag=True, help='运行演示,展示前后对比效果')
def main(demo):
    """合规日志格式化工具 - 符合等保三级审计要求"""

    if demo:
        run_demo()
    else:
        console.print("[yellow]使用 --demo 查看效果演示[/yellow]")
        console.print("\n[cyan]在代码中使用:[/cyan]")
        console.print("""
from compliance_log_formatter import ComplianceLogger

logger = ComplianceLogger()
logger.log(
    message="用户登录成功",
    user_id="user123",
    ip="192.168.1.100",
    resource_id="auth_service",
    action="login",
    result="success"
)
        """)


def run_demo():
    """运行演示"""

    # 展示"之前"的混乱日志
    console.print("\n[red bold]=== 之前 (杂乱无章,不符合审计要求) ===[/red bold]\n")
    console.print("User logged in")
    console.print("Processing request...")
    console.print("Error occurred")
    console.print("Operation completed")

    console.print("\n[green bold]=== 之后 (标准化审计日志,符合等保三级) ===[/green bold]\n")

    # 创建合规日志记录器
    logger = ComplianceLogger("demo")

    # 记录几条示例日志
    logger.log(
        message="用户登录成功",
        user_id="user123",
        ip="192.168.1.100",
        resource_id="auth_service",
        action="login",
        result="success"
    )

    logger.log(
        message="查询用户数据",
        user_id="user123",
        ip="192.168.1.100",
        resource_id="user_database",
        action="query",
        result="success"
    )

    logger.log(
        message="删除文件失败",
        user_id="admin001",
        ip="192.168.1.50",
        resource_id="file_system",
        action="delete",
        result="failure",
        level="ERROR"
    )

    console.print("\n[green]所有日志都包含审计必需的 Who, When, What, Result 字段[/green]")


if __name__ == "__main__":
    main()
