import torch
from src.unet_model import OutputLayer

# Create output layer for binary segmentation
output_layer = OutputLayer(64, 1)

# Simulate decoder output
x = torch.randn(1, 64, 256, 256)

# Forward pass
output = output_layer(x)

print("Input shape:", x.shape)
print("Output shape:", output.shape)

assert output.shape == (1, 1, 256, 256)

print("OutputLayer test passed!")