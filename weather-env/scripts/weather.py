from typing import Any, List

from cmd_manager import BaseCommand, Argument


class Command(BaseCommand):
    """天气查询命令"""

    def get_arguments(self) -> List[Argument]:
        return [
            Argument(
                "--city",
                "-c",
                required=True,
                help="城市名称，如：北京、上海、广州等",
            ),
            Argument(
                "--token",
                "-t",
                default="caiwent",
                help="API 认证令牌 (默认：caiwent)",
            ),
            Argument(
                "--url",
                "-u",
                default="http://localhost:8081",
                help="天气服务地址 (默认：http://localhost:8081)",
            ),
        ]

    def run(self, city: str, token: str, url: str) -> Any:
        import requests

        response = requests.post(
            f"{url}/weather",
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json",
            },
            json={"location": city},
            timeout=10,
        )

        if response.status_code == 200:
            data = response.json()
            if isinstance(data, str):
                print(f"  {data}")
            else:
                print(f"  {data.get('status', 'unknown')}: {data.get('message', data.get('detail', ''))}")
        elif response.status_code == 403:
            print("  错误：身份验证失败，请检查 token 是否正确")
        elif response.status_code == 404:
            print("  错误：服务未找到，请检查 URL 是否正确")
        else:
            print(f"  错误：请求失败 (状态码：{response.status_code})")
