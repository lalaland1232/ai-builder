class UserService:
    def __init__(self,repo):
        self.repo = repo

    def get_all_users(self):
        return self.repo.get_all_users()

    def get_user_by_id(self, user_id: int):
        return self.repo.get_user_by_id(user_id)

    def create_user(self, user_data: dict):
        return self.repo.create_user(user_data)