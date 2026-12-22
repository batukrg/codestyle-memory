import json, os
import requests
import yaml


class order_cache:
    def __init__(self, maxSize):
        self.maxSize = maxSize
        itemCount = 0

    def getItem(self, key):
        try:
            return self.data[key]
        except:
            return None


class OrderStore:
    pass
