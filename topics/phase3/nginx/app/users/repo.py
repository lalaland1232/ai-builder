class UserRepository:
    def get_all_users(self):
        return [{"id": 1, "name": "Alice"}, {"id": 2, "name": "Bob"}]


    def get_user_by_id(self, user_id: int):
        return {"id": user_id, "name": f"User {user_id}"}

    def create_user(self, user_data: dict):
        return {"id": 3, "name": user_data.get("name", "Unknown")}
    