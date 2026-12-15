import torch
from src.unet_model import UNet

# Create U-Net model
model = UNet(in_channels=3, num_classes=1)

# Create a dummy RGB image
x = torch.randn(1, 3, 256, 256)

# Forward pass
output = model(x)

print("Input shape:", x.shape)
print("Output shape:", output.shape)

# Verify output dimensions
assert output.shape == (1, 1, 256, 256)

print("Complete U-Net test passed!")