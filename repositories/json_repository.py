import os
import json

class JsonRepository:
    def __init__(self, filename):
        self.filename = os.path.join("database", filename)
        self._ensure_file_exists()

    def _ensure_file_exists(self):
        if not os.path.exists("database"):
            os.makedirs("database")
        if not os.path.exists(self.filename):
            with open(self.filename, "w", encoding="utf-8") as f:
                json.dump([], f)

    def read(self):
        try:
            with open(self.filename, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def write(self, data):
        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

    def get_all(self):
        return self.read()

    def get_by_id(self, item_id):
        items = self.read()
        for item in items:
            if item.get("id") == item_id:
                return item
        return None

    def add(self, item_data):
        items = self.read()
        items.append(item_data)
        self.write(items)

    def update(self, item_id, updated_data):
        items = self.read()
        for i, item in enumerate(items):
            if item.get("id") == item_id:
                items[i] = updated_data
                self.write(items)
                return True
        return False

    def delete(self, item_id):
        items = self.read()
        new_items = [item for item in items if item.get("id") != item_id]
        if len(new_items) < len(items):
            self.write(new_items)
            return True
        return False