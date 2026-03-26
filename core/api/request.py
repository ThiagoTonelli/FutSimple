import requests as _rq
import os as _os
from .retry import Retry as _Retry

class Request:
    def __init__(self, url=None, headers=None, data=None):
        self.url = url
        self.headers = headers
        self.data = data

    @_Retry(retries=3, delay=2)
    def get(self):
        self.url = 'https://sports.bzzoiro.com/api/teams/?country=Brazil'
        self.headers = {
            'Authorization': f'Token {_os.getenv("API_KEY")}',
            'Content-Type': 'application/json'
        }
        self.data = None

        response = _rq.get(url=self.url, headers=self.headers)
        if response.status_code == 200:
            print(response.status_code)
            print(response.json())
        else:
            print(f'Erro: {response.status_code} - {response.text}')
            