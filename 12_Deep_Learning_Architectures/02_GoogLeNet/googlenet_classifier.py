import torch
from torchvision.models import googlenet, GoogLeNet_Weights
from PIL import Image

weights = GoogLeNet_Weights.DEFAULT
model = googlenet(weights=weights)
model.eval()

image = Image.open(r"C:\Users\HIMANI\dog.jpg").convert("RGB")

preprocess = weights.transforms()
input_tensor = preprocess(image).unsqueeze(0)

with torch.no_grad():
    outputs = model(input_tensor)

probabilities = torch.softmax(outputs, dim=1)

top5_prob, top5_indices = torch.topk(probabilities[0], 5)

categories = weights.meta["categories"]

print("\nGoogLeNet Final Classifier Predictions")
print("-" * 45)

for prob, idx in zip(top5_prob, top5_indices):
    print(
        f"{categories[idx.item()]}: "
        f"{prob.item() * 100:.2f}%"
    )