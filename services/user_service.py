from repositories.json_repository import JsonRepository

class UserService:
    def __init__(self):
        self.repo = JsonRepository("users.json")

    def butun_musteriler(self):
        users = self.repo.read()
        return [u for u in users if u["rol"] == "customer"]