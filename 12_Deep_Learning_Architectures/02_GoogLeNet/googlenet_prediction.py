
import torch
from torchvision.models import googlenet, GoogLeNet_Weights
from PIL import Image

# 1. Load pretrained GoogLeNet
weights = GoogLeNet_Weights.DEFAULT
model = googlenet(weights=weights)
model.eval()

# 2. Load and preprocess the image
image_path = r"C:\Users\HIMANI\dog.jpg"

image = Image.open(image_path).convert("RGB")

preprocess = weights.transforms()
input_tensor = preprocess(image).unsqueeze(0)

# 3. Perform prediction
with torch.no_grad():
    outputs = model(input_tensor)

# 4. Get Top-5 predictions
probabilities = torch.nn.functional.softmax(outputs[0], dim=0)
top5_prob, top5_indices = torch.topk(probabilities, 5)

categories = weights.meta["categories"]

# 5. Display results
print("\nGoogLeNet - Top 5 Predictions")
print("-" * 40)

for probability, index in zip(top5_prob, top5_indices):
    label = categories[index.item()]
    confidence = probability.item() * 100

    print(f"{label}: {confidence:.2f}%")
