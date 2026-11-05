class Room:
    def __init__(self, room_id, name, capacity):
        self.room_id = room_id
        self.name = name
        self.capacity = capacity

    def display_info(self):
        return f"{self.name} - Capacity: {self.capacity}"