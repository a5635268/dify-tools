#!/usr/bin/env python3
"""
天气查询 CLI 工具

使用方法:
    uv run cli weather --city 北京
    uv run cli weather -c 上海 -t itcast
    uv run cli weather --city 广州 --url http://localhost:8081
"""

from cmd_manager import ManagementCommandSystem

if __name__ == "__main__":
    # 创建命令管理系统
    management = ManagementCommandSystem()

    # 注册 scripts 目录下的所有命令
    management.register(package="scripts")

    # 创建并运行 CLI
    cli = management.create_cli()
    cli()
