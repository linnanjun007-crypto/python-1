from flask import Flask, request, jsonify
from collections import namedtuple
from werkzeug.exceptions import HTTPException
import traceback
from resource.User import RegisterResource, LoginResource


# @app.route('/data1', methods=['POST'])  #注册路由
# def login():
#     username = request.args.get("username")
#     password = request.args.get("password")
#     print("username", username)
#     print("password", password)
#     return "Hello, Flask!111111111"


app = Flask(__name__)


Route = namedtuple("Route", ["rule", "methods", "visibility", "resource"])


URL_RULE_TABLE = [
    Route(
        '/login',
        ['POST', 'GET', 'PUT', 'DELETE'],
        [],
        LoginResource
    ),
    Route(
        '/register',
        ['POST'],
        [],
        RegisterResource
    )
]

for t in URL_RULE_TABLE:
    r = t.resource
    view_func = r.as_view(r.__name__.lower())
    app.add_url_rule(
        rule=t.rule,
        methods=t.methods,
        view_func=view_func,
        provide_automatic_options=False
    )
