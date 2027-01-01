import requests

class APIClient:
    def __init__(self,base_url,timeout = 10):
        self.base_url = base_url
        self.timeout = timeout

    def get(self,resource_path,params={}):
        return requests.get(self.base_url+resource_path,timeout=self.timeout,params=params)
    
