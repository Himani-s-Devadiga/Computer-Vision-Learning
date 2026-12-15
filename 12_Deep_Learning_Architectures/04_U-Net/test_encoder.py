import torch
from src.unet_model import Encoder

# Create Encoder
encoder = Encoder(3, 64)

# Dummy RGB image
x = torch.randn(1, 3, 256, 256)

# Forward pass
features, pooled = encoder(x)

print("Input shape:", x.shape)
print("Features shape:", features.shape)
print("Pooled shape:", pooled.shape)

# Verify dimensions
assert features.shape == (1, 64, 256, 256)
assert pooled.shape == (1, 64, 128, 128)

print("Encoder test passed!")