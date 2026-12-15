
import torch
from src.unet_model import DoubleConv


# Create DoubleConv model
model = DoubleConv(3, 64)

# Create a dummy RGB image
x = torch.randn(1, 3, 256, 256)

# Forward pass
output = model(x)

print("Input shape:", x.shape)
print("Output shape:", output.shape)

# Verify output
assert output.shape == (1, 64, 256, 256)

print("DoubleConv test passed!")
