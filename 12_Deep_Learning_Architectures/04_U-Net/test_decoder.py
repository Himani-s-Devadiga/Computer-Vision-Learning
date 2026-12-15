import torch
from src.unet_model import Decoder

# Create Decoder
decoder = Decoder(
    in_channels=1024,
    skip_channels=512,
    out_channels=512
)

# Simulate bottleneck output
x = torch.randn(1, 1024, 16, 16)

# Simulate encoder skip connection
skip = torch.randn(1, 512, 32, 32)

# Forward pass
output = decoder(x, skip)

print("Decoder input shape:", x.shape)
print("Skip connection shape:", skip.shape)
print("Decoder output shape:", output.shape)

assert output.shape == (1, 512, 32, 32)

print("Decoder test passed!")