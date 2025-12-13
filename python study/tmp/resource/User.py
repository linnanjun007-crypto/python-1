from flask import request
from flask_apispec import MethodResource, use_kwargs


class LoginResource(MethodResource):

    def get(self):
        print("get")
        return {"status": "get"}


    def post(self):
        print("post")
        return {"status": "post"}

    def put(self):
        print("put")
        return {"status": "put"}

    def delete(self):
        print("delete")
        return {"status": "delete"}


class RegisterResource(MethodResource):

    def get(self):
        print("get")
        return {"status": "get"}

    def post(self, username=None, password=None, phone=None):
        print("post")
        return {"status": "post"}

    def put(self):
        print("put")
        return {"status": "put"}

    def delete(self):
        print("delete")
        return {"status": "delete"}