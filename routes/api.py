from flask import Flask, request, redirect, jsonify
import json
import uuid
import os

def api(app: Flask):
    @app.route("/")
    def index():
        return jsonify({"status": "UP", "name": "URL-Shortener Flask", "usage": "https://localhost:500/url?id=makeAnIdFirstWithAPostRequestAtThisRouteWithAKeyNamedurlAndCopyTheIdAndPutItInThisIdKey"})
    @app.route("/url", methods=["GET", "POST"])
    def url():
        
        if request.method == "GET":
            id = request.args.get("id") # http://localhost:5000/url?id=xyz
            try:
                os.makedirs("data", exist_ok=True)
                with open("data/urls.json", "r") as f:
                    data = json.load(f)
                    
            except FileNotFoundError:
                with open("data/urls.json", "w") as f:
                    json.dump({}, f)
                
                return "<h1>404 Page Not Found</h1>"
                
            try:
                url = data[id]
            except KeyError:
                return "<h1>404 Page Not Found</h1>"
            
            return redirect(data[id])
        
        
        elif request.method == "POST":
            url = request.get_json()["url"]
            id = uuid.uuid4().hex
            
            try:
                os.makedirs("data", exist_ok=True)
                with open("data/urls.json", "r") as f:
                    data = json.load(f)
            except FileNotFoundError:
                data = {}
            
            data[id] = url
           
            with open("data/urls.json", "w") as f:
                json.dump(data, f, indent=2)
           
            return jsonify({"Message": "Completed", "url":f"http://localhost:5000/url?id={id}", "code":201}),201