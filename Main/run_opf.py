from compiler.otx_compiler import compile_otx
from runtime.opf_runtime import OPFRuntime
import json

opf = compile_otx("example.otx")
instructions = json.load(open(opf))

engine = OPFRuntime()
engine.run(instructions)
