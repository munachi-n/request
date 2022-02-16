import urllib.request
import urllib.parse
import json

class Request:
    def __init__(self, url):
        self.url = url
        self.headers = {}
        self.data = None
    
    def header(self, key, value):
        self.headers[key] = value
        return self
    
    def get(self):
        req = urllib.request.Request(self.url, headers=self.headers)
        with urllib.request.urlopen(req) as response:
            return response.read().decode('utf-8')
    
    def post(self, data):
        self.data = urllib.parse.urlencode(data).encode('utf-8')
        req = urllib.request.Request(self.url, data=self.data, headers=self.headers)
        with urllib.request.urlopen(req) as response:
            return response.read().decode('utf-8')
    
    def json(self):
        response = self.get()
        return json.loads(response)
