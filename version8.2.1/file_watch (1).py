import os

class FileWatch:
    def __init__(self, file_name):
        self.file_name = file_name
        self.time = 0
    def poll(self):
        new_time = os.path.getmtime(self.file_name)
        if new_time > self.time:
            self.time = new_time
            return True
        return False
