import requests as _rq
import os as _os
from .retry import Retry as _Retry

class Request:
    
    def __init__(self, url=None, headers=None):
        self.url = url
        self.headers = headers

    @_Retry(retries=3, delay=2)
    def get(self):
        #self.url = 'https://sports.bzzoiro.com/api/teams/?country=Brazil'
        self.headers = {
            'Authorization': f'Token {_os.getenv("API_KEY")}',
            'Content-Type': 'application/json'
        }

        response = _rq.get(url=self.url, headers=self.headers)
        if response.status_code == 200:
            return response.json()
        else:
            raise Exception(f'Erro: {response.status_code} - {response.text}')

    @property
    def url(self):
        return self.url

    @url.setter   
    def set(self, url=None):
        self.url = url