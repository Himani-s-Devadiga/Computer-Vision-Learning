
# GoogLeNet (Inception v1)

## 1. Overview

GoogLeNet, also known as Inception v1, is a Convolutional Neural Network (CNN) introduced by Google in 2014.

It uses Inception modules to extract features at multiple scales through parallel convolution and pooling branches.

## 2. Key Architectural Concepts

- **22 learnable layers**
- **9 Inception modules**
- Parallel 1×1, 3×3, and 5×5 convolution branches.
- Max-pooling branch followed by 1×1 convolution.
- 1×1 convolutions reduce computational cost.
- Auxiliary classifiers provide additional supervision during training.
- Global Average Pooling is used before the final classifier.

## 3. Practical Implementation

This project uses the pretrained GoogLeNet model available in Torchvision.

### Technologies Used

- Python
- PyTorch
- Torchvision
- Pillow

### Implementation Steps

1. Load pretrained ImageNet weights.
2. Load an input image.
3. Apply the model's required preprocessing.
4. Perform inference using GoogLeNet.
5. Calculate class probabilities.
6. Display the Top-5 predictions.

## 4. Prediction Results

**Input Image:** `dog.jpg`

| Rank | Prediction | Confidence |
|---|---|---:|
| 1 | Samoyed | 93.78% |
| 2 | Pomeranian | 0.83% |
| 3 | Great Pyrenees | 0.56% |
| 4 | Arctic fox | 0.55% |
| 5 | White wolf | 0.47% |

## 5. How to Run

### Install Dependencies

```bash
pip install torch torchvision pillow
```

### Run the Script

```bash
python googlenet_prediction.py
```

## 6. Learning Outcomes

- Implemented image classification using pretrained GoogLeNet.
- Understood the practical use of transfer learning for image classification.
- Learned how to preprocess input images for pretrained CNN models.
- Performed inference and interpreted Top-5 class predictions and confidence scores.
