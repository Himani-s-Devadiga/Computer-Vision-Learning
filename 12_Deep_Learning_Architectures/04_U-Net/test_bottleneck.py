import torch
from src.unet_model import Bottleneck

# Create Bottleneck
bottleneck = Bottleneck(512, 1024)

# Simulate encoder output
x = torch.randn(1, 512, 16, 16)

# Forward pass
output = bottleneck(x)

print("Input shape:", x.shape)
print("Output shape:", output.shape)

assert output.shape == (1, 1024, 16, 16)

print("Bottleneck test passed!")