import onnx
model = onnx.load("rec.onnx")
for inp in model.graph.input:
    print("Input:", inp.name, [d.dim_value for d in inp.type.tensor_type.shape.dim])
for out in model.graph.output:
    print("Output:", out.name, [d.dim_value for d in out.type.tensor_type.shape.dim])