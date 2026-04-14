"""CLI测试"""

from click.testing import CliRunner
from compliance_log_formatter.cli import main


def test_cli_help():
    """测试CLI帮助信息"""
    runner = CliRunner()
    result = runner.invoke(main, ['--help'])
    assert result.exit_code == 0
    assert '合规日志格式化工具' in result.output


def test_cli_demo():
    """测试演示模式"""
    runner = CliRunner()
    result = runner.invoke(main, ['--demo'])
    assert result.exit_code == 0
