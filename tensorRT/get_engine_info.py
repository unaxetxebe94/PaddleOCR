import tensorrt as trt

def inspect_engine(engine_file: str):
    logger = trt.Logger(trt.Logger.INFO)

    with open(engine_file, "rb") as f:
        engine_data = f.read()

    runtime = trt.Runtime(logger)
    engine: trt.ICudaEngine = runtime.deserialize_cuda_engine(engine_data)

    if engine is None:
        print("[ERROR] No se pudo deserializar el engine.")
        return

    print(f"Engine: {engine_file}")
    print(f"  Number of IO Tensors: {engine.num_io_tensors}")

    print("\nBindings (inputs/outputs):")
    for idx in range(engine.num_io_tensors):
        name = engine.get_tensor_name(idx)
        dtype = engine.get_tensor_dtype(name)
        shape = engine.get_tensor_shape(name)
        mode = engine.get_tensor_mode(name)
        print(f"  - {'INPUT' if mode == trt.TensorIOMode.INPUT else 'OUTPUT'}: {name}")
        print(f"      dtype : {dtype.name}")
        print(f"      shape : {tuple(shape)}")

    # print("\nEngineInspector info (si está disponible):")
    # inspector = engine.create_engine_inspector()
    # if inspector:
    #     info = inspector.get_engine_information(trt.LayerInformationFormat.JSON)
    #     print(info)  # ya devuelve string

if __name__ == "__main__":
    import sys
    if len(sys.argv) != 2:
        print("Uso: python get_engine_info.py <engine.plan o .engine>")
    else:
        inspect_engine(sys.argv[1])