import requests


class LLMClient:
    def post(self, url, headers, payload):
        response = requests.post(
            url=url,
            headers=headers,
            json=payload,
            timeout=30,
        )
        return response