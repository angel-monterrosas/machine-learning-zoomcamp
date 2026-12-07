from io import BytesIO
from urllib import request

import numpy as np
from PIL import Image
import onnxruntime as ort


def download_image(url):
    with request.urlopen(url, timeout=30) as response:
        return Image.open(BytesIO(response.read())).convert("RGB")


def prepare_image(image):
    image = image.resize((200, 200), Image.Resampling.BILINEAR)
    array = np.asarray(image, dtype=np.float32) / 255.0
    array = (
        array - np.array([0.485, 0.456, 0.406], dtype=np.float32)
    ) / np.array([0.229, 0.224, 0.225], dtype=np.float32)
    return np.transpose(array, (2, 0, 1))[None, ...]


SAMPLE_URL = "https://habrastorage.org/webt/yf/_d/ok/yf_dokzqy3vcritme8ggnzqlvwa.jpeg"

session = ort.InferenceSession(
    "hair_classifier_v1.onnx",
    providers=["CPUExecutionProvider"],
)

print("=== Q1: Nodos del modelo ===")
print("Entradas:")
for i in session.get_inputs():
    print("  ", i.name, i.shape, i.type)
print("Salidas:")
for o in session.get_outputs():
    print("  ", o.name, o.shape, o.type)

image = download_image(SAMPLE_URL)
tensor = prepare_image(image)

print("\n=== Q3: tensor[0,0,0,0] ===")
print(round(float(tensor[0, 0, 0, 0]), 3))

output = session.run(["output"], {"input": tensor})[0]
prob = float(np.asarray(output).reshape(-1)[0])
print("\n=== Q4: straight_probability ===")
print(round(prob, 3))