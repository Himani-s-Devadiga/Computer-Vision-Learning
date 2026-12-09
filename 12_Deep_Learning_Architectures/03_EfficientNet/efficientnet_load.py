
import torch
from PIL import Image
from torchvision.models import efficientnet_b0, EfficientNet_B0_Weights

# 1. Load pretrained EfficientNet-B0
weights = EfficientNet_B0_Weights.DEFAULT
model = efficientnet_b0(weights=weights)
model.eval()

print("EfficientNet-B0 loaded successfully!")

# 2. Load image
image_path = "images/dog.png"

image = Image.open(image_path).convert("RGB")

# 3. Preprocess image
preprocess = weights.transforms()
input_tensor = preprocess(image).unsqueeze(0)

# 4. Make prediction
with torch.no_grad():
    output = model(input_tensor)

# 5. Convert scores into probabilities
probabilities = torch.nn.functional.softmax(output[0], dim=0)

# 6. Get Top 5 predictions
top5_prob, top5_catid = torch.topk(probabilities, 5)

categories = weights.meta["categories"]

print("\nTop 5 Predictions:")
print("----------------------")

for i in range(5):
    print(
        f"{categories[top5_catid[i]]}: "
        f"{top5_prob[i].item() * 100:.2f}%"
    )
