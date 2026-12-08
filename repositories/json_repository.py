import json
import os

class JsonRepository:
    def __init__(self, filename):
        self.filename = "database/" + filename
        if not os.path.exists("database"):
            os.makedirs("database")
        if not os.path.exists(self.filename):
            with open(self.filename, "w") as f:
                json.dump([], f)

    def read(self):
        try:
            with open(self.filename, "r") as f:
                return json.load(f)
        except:
            return []

    def write(self, data):
        with open(self.filename, "w") as f:
            json.dump(data, f, indent=4)