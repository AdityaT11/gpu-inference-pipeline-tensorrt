import onnxruntime as ort
import numpy as np

# Load ONNX model
session = ort.InferenceSession("model.onnx")

input_name = session.get_inputs()[0].name

# Dummy input
dummy_input = np.random.randn(1,1,28,28).astype(np.float32)

# Run inference
output = session.run(None, {input_name: dummy_input})

print("ONNX inference successful ✅")
print("Output:", output)