
from torchvision.models import googlenet, GoogLeNet_Weights

model = googlenet(
    weights=GoogLeNet_Weights.DEFAULT,
    aux_logits=True
)

# Inspect the first Inception module
module = model.inception3a

print("GoogLeNet - Inception 3a")
print("-" * 40)

print("Branch 1:", module.branch1)
print("Branch 2:", module.branch2)
print("Branch 3:", module.branch3)
print("Branch 4:", module.branch4)

# Calculate output channels
channels = [64, 128, 32, 32]

print("\nOutput channels:")
print("Total:", sum(channels))

import torch

x = torch.randn(1, 192, 28, 28)

with torch.no_grad():
    b1 = module.branch1(x)
    b2 = module.branch2(x)
    b3 = module.branch3(x)
    b4 = module.branch4(x)

output = torch.cat([b1, b2, b3, b4], dim=1)

print("\nBranch Shapes:")
print("Branch 1:", tuple(b1.shape))
print("Branch 2:", tuple(b2.shape))
print("Branch 3:", tuple(b3.shape))
print("Branch 4:", tuple(b4.shape))
print("Final Output:", tuple(output.shape))

print("\nGoogLeNet Auxiliary Classifiers")
print("-" * 40)

print("Auxiliary classifier 1:", model.aux1)
print("\nAuxiliary classifier 2:", model.aux2)

print("\nTraining mode:", model.training)

model.eval()

print("After eval():", model.training)
print("Auxiliary classifier 1:", model.aux1)
print("Auxiliary classifier 2:", model.aux2)

print("\nAuxiliary Classifier Inspection")
print("-" * 40)

print("Auxiliary classifier 1:", type(model.aux1).__name__)
print("Auxiliary classifier 2:", type(model.aux2).__name__)

model.train()

print("\nTraining mode:", model.training)

model.eval()

print("Evaluation mode:", model.training)

import torch

# Create a sample RGB image (224 × 224)
x = torch.randn(1, 3, 224, 224)

# Training mode
model.train()

with torch.no_grad():
    train_output = model(x)

print("\nTraining Output")
print("-" * 40)
print("Main output:", train_output.logits.shape)
print("Auxiliary output 1:", train_output.aux_logits2.shape)
print("Auxiliary output 2:", train_output.aux_logits1.shape)

# Evaluation mode
model.eval()

with torch.no_grad():
    eval_output = model(x)

print("\nEvaluation Output")
print("-" * 40)
print("Main output:", eval_output.shape)

print("\nGoogLeNet Final Classifier")
print("-" * 40)

print("Average Pooling:", model.avgpool)
print("Dropout:", model.dropout)
print("Final Fully Connected Layer:", model.fc)