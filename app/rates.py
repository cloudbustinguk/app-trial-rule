import requests


def rates():
    return requests.get('https://rates.example.com/v1', timeout=20)
