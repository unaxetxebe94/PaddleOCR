# Docker Paddle-Paddle (PP-OCRv5)

Esta es una imagen de Docker para hacer operaciones de exportación a ONNX, ya que el framework no funciona bien en Windows. 

## Comandos para la exportación
Exportar a ONNX con entrada y salida dinámica:
```bash
paddle2onnx --model_dir en_PP-OCRv5_mobile_rec_infer_ --model_filename inference.json --params_filename inference.pdiparams --save_file onnx/rec_h32_w320.onnx
```

## Comando para crear el engine con la entrada y salida fija
El siguiente comando se ejecutará desde una maquina con la versión de TensorRT que nos conviene tener, es decir, fuera del contenedor:
```bash
trtexec --onnx=.\data\onnx\rec.onnx --minShapes=x:1x3x48x480 --optShapes=x:1x3x48x480 --maxShapes=x:1x3x48x480 --saveEngine=.\tensorRT\rec_h48_w480.engine
```