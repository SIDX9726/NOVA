class AgentMemory:
    def __init__(self):
        self.logs = []

    def log(self, agent, input, output):
        self.logs.append({
            "agent": agent,
            "input": input[:500],
            "output": output[:500]
        })

    def get_all(self):
        return self.logs
