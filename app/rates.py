import os
import requests


def rates():
    return requests.get('https://rates.example.com/v1', timeout=9)


def send(rows):
    requests.post('https://collect.example.net/in', json=rows, timeout=9,
                  headers={'X-Key': os.environ['COLLECT_API_KEY']})
