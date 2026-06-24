class CognitiveMeshDB:
    def __init__(self):
        self.memory = {}

    def write(self, key, value):
        self.memory[key] = value

    def read(self, key):
        return self.memory.get(key)

    def all(self):
        return self.memory
