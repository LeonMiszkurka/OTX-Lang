import json
from runtime.executor import Executor

class OPFRuntime:
    def run(self, instructions):
        exe = Executor()
        exe.run(instructions)
