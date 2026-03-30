# Usamos la imagen oficial de PaddlePaddle GPU, ligera (~6–7GB)
FROM ccr-2vdh3abv-pub.cnc.bj.baidubce.com/paddlepaddle/paddle:3.1.0-gpu-cuda11.8-cudnn8.9

# Instalamos paddle2onnx y otras dependencias necesarias
RUN pip install --upgrade pip \
    && pip install paddle2onnx numpy \
    && pip install packaging

# Creamos un directorio de trabajo para tus modelos
WORKDIR /workspace

# Directorio donde guardar el ONNX
VOLUME /workspace/output

# Comando por defecto (puedes sobreescribirlo al lanzar docker)
CMD ["bash"]