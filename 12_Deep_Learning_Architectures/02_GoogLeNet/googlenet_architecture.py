
from torchvision.models import googlenet, GoogLeNet_Weights

# Load pretrained GoogLeNet
model = googlenet(weights=GoogLeNet_Weights.DEFAULT)

# Display complete architecture
print(model)

# Count total parameters
total_params = sum(p.numel() for p in model.parameters())

# Count trainable parameters
trainable_params = sum(
    p.numel() for p in model.parameters() if p.requires_grad
)

print("\nModel Summary")
print("-" * 40)
print(f"Total parameters: {total_params:,}")
print(f"Trainable parameters: {trainable_params:,}")

# Display Inception modules
print("\nInception Modules")
print("-" * 40)

for name, layer in model.named_children():
    if name.startswith("inception"):
        print(name, ":", layer)
