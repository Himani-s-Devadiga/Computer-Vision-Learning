
import torch
from torch import nn
from torchvision.models import efficientnet_b0, EfficientNet_B0_Weights

# 1. Load pretrained EfficientNet-B0
weights = EfficientNet_B0_Weights.DEFAULT
model = efficientnet_b0(weights=weights)

print("Pretrained EfficientNet-B0 loaded successfully!")

# 2. Freeze pretrained feature layers
for param in model.features.parameters():
    param.requires_grad = False

# 3. Replace original classifier
model.classifier[1] = nn.Linear(1280, 1)

# 4. Display updated classifier
print("\nNew Classifier:")
print(model.classifier)

# 5. Count trainable parameters
trainable_params = sum(
    p.numel() for p in model.parameters() if p.requires_grad
)

print("\nTrainable Parameters:", trainable_params)

from torchvision import datasets, transforms

# 6. Define image transformations
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor()
])

# 7. Load training dataset
train_dataset = datasets.ImageFolder(
    "dataset/train",
    transform=transform
)

# 8. Load validation dataset
val_dataset = datasets.ImageFolder(
    "dataset/val",
    transform=transform
)

# 9. Display dataset information
print("\nClasses:", train_dataset.classes)
print("Class mapping:", train_dataset.class_to_idx)
print("Training images:", len(train_dataset))
print("Validation images:", len(val_dataset))

from torch.utils.data import DataLoader

# 10. Create DataLoaders
train_loader = DataLoader(
    train_dataset,
    batch_size=2,
    shuffle=True
)

val_loader = DataLoader(
    val_dataset,
    batch_size=2,
    shuffle=False
)

# 11. Inspect one batch
images, labels = next(iter(train_loader))

print("\nImage batch shape:", images.shape)
print("Labels:", labels)
print("Label batch shape:", labels.shape)

# 12. Forward pass
model.eval()

with torch.no_grad():
    outputs = model(images)

print("\nModel Output:", outputs)
print("Output Shape:", outputs.shape)

# 13. Convert logits into probabilities
probabilities = torch.sigmoid(outputs)

# 14. Convert probabilities into class predictions
predictions = (probabilities >= 0.5).int()

print("\nProbabilities:", probabilities)
print("Predicted Classes:", predictions)

# 15. Define loss function
criterion = nn.BCEWithLogitsLoss()

# 16. Prepare labels
labels = labels.float().unsqueeze(1)

# 17. Calculate loss
loss = criterion(outputs, labels)

print("\nActual Labels:", labels)
print("Training Loss:", loss.item())

# 18. Define optimizer
optimizer = torch.optim.Adam(
    model.classifier.parameters(),
    lr=0.001
)

print("\nOptimizer:", optimizer)

# 19. Train the classifier

epochs = 5

for epoch in range(epochs):

    model.train()
    total_loss = 0

    for images, labels in train_loader:

        # Prepare labels
        labels = labels.float().unsqueeze(1)

        # Forward pass
        outputs = model(images)

        # Calculate loss
        loss = criterion(outputs, labels)

        # Backpropagation
        optimizer.zero_grad()
        loss.backward()

        # Update weights
        optimizer.step()

        total_loss += loss.item()

    average_loss = total_loss / len(train_loader)

    print(f"Epoch [{epoch+1}/{epochs}], Loss: {average_loss:.4f}")

# 20. Evaluate the model

model.eval()

correct = 0
total = 0

with torch.no_grad():

    for images, labels in val_loader:

        outputs = model(images)

        probabilities = torch.sigmoid(outputs)

        predictions = (probabilities >= 0.5).int()

        correct += (predictions.squeeze(1) == labels).sum().item()

        total += labels.size(0)

accuracy = 100 * correct / total

print("\nValidation Accuracy:", accuracy, "%")

# 21. Save trained model

torch.save(
    model.state_dict(),
    "efficientnet_cat_dog.pth"
)

print("\nModel saved successfully!")