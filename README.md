# compliance-log-formatter

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-Apache%202.0-green.svg)](LICENSE)
[![PyPI](https://img.shields.io/badge/pypi-v0.1.0-orange.svg)](https://pypi.org/project/compliance-log-formatter/)

> Format logs into standardized JSON that meets "Level 3 Classified Protection" audit requirements

> 将日志格式化为符合"等保三级"审计要求的标准JSON

---

## English

### Overview

A Python logging formatter that transforms messy logs into standardized, audit-compliant JSON format. Ensures all logs contain the essential audit fields: **Who** (user_id, ip), **When** (timestamp), **What** (resource_id, action), and **Result** (success/failure/pending).

### Before & After

**Before** (Messy, non-compliant):
```
User logged in
Processing request...
Error occurred
Operation completed
```

**After** (Standardized, audit-compliant):
```json
{"timestamp": "2026-03-04T10:30:00.123456Z", "user_id": "user123", "ip": "192.168.1.100", "resource_id": "auth_service", "action": "login", "result": "success", "level": "INFO", "message": "User logged in successfully"}
```

### Key Features

- ✅ **Enforces audit-required fields** (Who, When, What, Result)
- ✅ **Standardized JSON output** for easy parsing and analysis
- ✅ **Extends Python's logging.Formatter** for seamless integration
- ✅ **JSON Schema validation** to ensure format correctness
- ✅ **Support for custom additional fields**
- ✅ **CLI demo tool** to visualize the transformation

### Quick Start

#### Installation

```bash
pip install compliance-log-formatter
```

#### Basic Usage

```python
from compliance_log_formatter import ComplianceLogger

logger = ComplianceLogger()

logger.log(
    message="User logged in successfully",
    user_id="user123",
    ip="192.168.1.100",
    resource_id="auth_service",
    action="login",
    result="success"
)
```

#### CLI Demo

```bash
compliance-log-formatter --demo
```

### Usage Guide

#### Using the Formatter Directly

```python
import logging
from compliance_log_formatter import ComplianceFormatter

handler = logging.StreamHandler()
handler.setFormatter(ComplianceFormatter())

logger = logging.getLogger()
logger.addHandler(handler)
logger.setLevel(logging.INFO)

logger.info("User login", extra={
    "user_id": "user123",
    "ip": "192.168.1.100",
    "resource_id": "auth_service",
    "action": "login",
    "result": "success"
})
```

#### Adding Custom Fields

```python
logger.log(
    message="System configuration updated",
    user_id="admin001",
    ip="192.168.1.50",
    resource_id="system_config",
    action="update",
    result="success",
    config_key="max_connections",
    old_value="100",
    new_value="200"
)
```

### Required Fields

| Field | Description | Example |
|-------|-------------|---------|
| `user_id` | User ID (Who) | "user123" |
| `ip` | IP address (Who) | "192.168.1.100" |
| `resource_id` | Resource ID (What) | "auth_service" |
| `action` | Action performed (What) | "login" |
| `result` | Operation result (Result) | "success" / "failure" / "pending" |
| `timestamp` | Timestamp (When) | Auto-generated |

### Project Structure

```
compliance-log-formatter/
├── .github/
│   └── workflows/          # CI/CD workflows
├── src/
│   └── compliance_log_formatter/
│       ├── __init__.py     # Package initialization
│       ├── __main__.py     # CLI entry point
│       ├── cli.py          # CLI commands
│       ├── core.py         # Core formatter
│       └── utils.py        # JSON Schema validation
├── tests/                  # Unit tests
├── examples/               # Usage examples
├── LICENSE                 # Apache 2.0 License
├── README.md              # This file
└── pyproject.toml         # Poetry configuration
```

### Tech Stack

- **Language**: Python 3.8+
- **Dependency Management**: Poetry
- **Core Libraries**:
  - `logging` (Standard library)
  - `jsonschema` - JSON Schema validation
  - `rich` - Terminal output formatting
  - `click` - CLI framework
- **Testing**: pytest
- **CI/CD**: GitHub Actions

### Development

#### Setup Development Environment

```bash
# Clone the repository
git clone https://github.com/PerryLink/compliance-log-formatter.git
cd compliance-log-formatter

# Install dependencies
pip install -e .

# Run tests
pytest tests/
```

#### Running Tests

```bash
# Install test dependencies
pip install pytest pytest-cov

# Run tests with coverage
pytest --cov=compliance_log_formatter --cov-report=html
```

### Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidelines.

### License

This project is licensed under the Apache License 2.0 - see the [LICENSE](LICENSE) file for details.

Copyright 2026 PerryLink <novelnexusai@outlook.com>

---

## 中文

### 概述

一个Python日志格式化工具,将杂乱的日志转换为标准化的、符合审计要求的JSON格式。确保所有日志都包含审计必需的字段:**Who**(操作人ID、IP)、**When**(时间戳)、**What**(资源ID、操作动作)和**Result**(操作结果)。

### 前后对比

**之前**(杂乱无章,不符合审计要求):
```
User logged in
Processing request...
Error occurred
Operation completed
```

**之后**(标准化,符合审计要求):
```json
{"timestamp": "2026-03-04T10:30:00.123456Z", "user_id": "user123", "ip": "192.168.1.100", "resource_id": "auth_service", "action": "login", "result": "success", "level": "INFO", "message": "用户登录成功"}
```

### 核心特性

- ✅ **强制包含审计必需字段**(Who, When, What, Result)
- ✅ **标准化JSON输出**,便于解析和分析
- ✅ **继承Python标准logging.Formatter**,无缝集成
- ✅ **JSON Schema验证**,确保格式正确
- ✅ **支持自定义额外字段**
- ✅ **CLI演示工具**,可视化展示转换效果

### 快速开始

#### 安装

```bash
pip install compliance-log-formatter
```

#### 基本使用

```python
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
```

#### CLI演示

```bash
compliance-log-formatter --demo
```

### 使用指南

#### 直接使用Formatter

```python
import logging
from compliance_log_formatter import ComplianceFormatter

handler = logging.StreamHandler()
handler.setFormatter(ComplianceFormatter())

logger = logging.getLogger()
logger.addHandler(handler)
logger.setLevel(logging.INFO)

logger.info("用户登录", extra={
    "user_id": "user123",
    "ip": "192.168.1.100",
    "resource_id": "auth_service",
    "action": "login",
    "result": "success"
})
```

#### 添加自定义字段

```python
logger.log(
    message="修改系统配置",
    user_id="admin001",
    ip="192.168.1.50",
    resource_id="system_config",
    action="update",
    result="success",
    config_key="max_connections",
    old_value="100",
    new_value="200"
)
```

### 必需字段

| 字段 | 说明 | 示例 |
|------|------|------|
| `user_id` | 操作人ID (Who) | "user123" |
| `ip` | 操作IP地址 (Who) | "192.168.1.100" |
| `resource_id` | 资源ID (What) | "auth_service" |
| `action` | 操作动作 (What) | "login" |
| `result` | 操作结果 (Result) | "success" / "failure" / "pending" |
| `timestamp` | 时间戳 (When) | 自动生成 |

### 项目结构

```
compliance-log-formatter/
├── .github/
│   └── workflows/          # CI/CD工作流
├── src/
│   └── compliance_log_formatter/
│       ├── __init__.py     # 包初始化
│       ├── __main__.py     # CLI入口点
│       ├── cli.py          # CLI命令
│       ├── core.py         # 核心格式化器
│       └── utils.py        # JSON Schema验证
├── tests/                  # 单元测试
├── examples/               # 使用示例
├── LICENSE                 # Apache 2.0许可证
├── README.md              # 本文件
└── pyproject.toml         # Poetry配置
```

### 技术栈

- **语言**: Python 3.8+
- **依赖管理**: Poetry
- **核心库**:
  - `logging` (标准库)
  - `jsonschema` - JSON Schema验证
  - `rich` - 终端输出美化
  - `click` - CLI框架
- **测试**: pytest
- **CI/CD**: GitHub Actions

### 开发

#### 搭建开发环境

```bash
# 克隆仓库
git clone https://github.com/PerryLink/compliance-log-formatter.git
cd compliance-log-formatter

# 安装依赖
pip install -e .

# 运行测试
pytest tests/
```

#### 运行测试

```bash
# 安装测试依赖
pip install pytest pytest-cov

# 运行测试并生成覆盖率报告
pytest --cov=compliance_log_formatter --cov-report=html
```

### 贡献

查看[CONTRIBUTING.md](CONTRIBUTING.md)了解贡献指南。

### 许可证

本项目采用Apache License 2.0许可证 - 详见[LICENSE](LICENSE)文件。

Copyright 2026 PerryLink <novelnexusai@outlook.com>
