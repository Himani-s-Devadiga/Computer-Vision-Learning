# EfficientNet – Image Classification and Transfer Learning using PyTorch

## 1. Overview

This project explores the EfficientNet convolutional neural network (CNN) architecture using PyTorch and Torchvision.

EfficientNet, introduced by Mingxing Tan and Quoc V. Le in 2019, uses **compound scaling** to balance network depth, width, and image resolution for improved accuracy and computational efficiency.

This project covers:
- EfficientNet architecture and its key components.
- Image classification using pretrained EfficientNet-B0.
- Transfer learning for custom cat-and-dog classification.
- Model training, validation, and saving.
- Comparison with ResNet and GoogLeNet.

## 2. EfficientNet Architecture

EfficientNet-B0 consists of:

- Stem convolution layer
- MBConv (Mobile Inverted Bottleneck Convolution) blocks
- Squeeze-and-Excitation (SE) blocks
- Swish (SiLU) activation
- Global Average Pooling
- Fully connected classification layer

### Model Details

| Property | Details |
|---|---|
| Model | EfficientNet-B0 |
| Parameters | 5,288,548 |
| Input resolution | 224 × 224 |
| Pretrained dataset | ImageNet |
| Output classes | 1,000 |

### Key Concepts

**MBConv:** Uses expansion, depthwise convolution, and projection layers to reduce computational cost.

**Squeeze-and-Excitation:** Learns channel-wise importance weights to recalibrate feature maps.

**Swish/SiLU:** Uses the activation function \(f(x)=x\cdot\sigma(x)\).

**Compound Scaling:** Scales network depth, width, and resolution together using a compound coefficient.

### EfficientNet Variants

| Variant | Input Resolution |
|---|---:|
| B0 | 224 × 224 |
| B1 | 240 × 240 |
| B2 | 260 × 260 |
| B3 | 300 × 300 |
| B4 | 380 × 380 |
| B5 | 456 × 456 |
| B6 | 528 × 528 |
| B7 | 600 × 600 |

## 3. Technologies Used

- Python
- PyTorch
- Torchvision
- Pillow (PIL)
- NumPy

## 4. Project Structure

```text
03_EfficientNet/
│
├── images/
│   └── dog.png
│
├── dataset/
│   ├── train/
│   │   ├── cats/
│   │   └── dogs/
│   │
│   └── val/
│       ├── cats/
│       └── dogs/
│
├── efficientnet_load.py
├── transfer_learning.py
├── efficientnet_cat_dog.pth
├── sample_output.txt
└── README.md
```

## 5. Implementation 1: Pretrained Image Classification

The first implementation uses pretrained EfficientNet-B0 weights trained on ImageNet.

### Workflow

1. Import the required libraries.
2. Load pretrained EfficientNet-B0 weights.
3. Set the model to evaluation mode.
4. Load the input image.
5. Preprocess the image and convert it into a tensor.
6. Pass the image through EfficientNet-B0.
7. Apply Softmax to convert logits into probabilities.
8. Extract and display the Top-5 predictions.

### Sample Output

```text
EfficientNet-B0 Image Classification

Top 5 Predictions:
----------------------
Samoyed: 27.76%
Eskimo dog: 20.40%
Siberian husky: 5.61%
white wolf: 4.74%
Great Pyrenees: 4.19%
```

## 6. Implementation 2: Transfer Learning and Fine-Tuning

Transfer learning uses knowledge learned from a pretrained model and adapts it to a new classification task.

In this implementation, pretrained EfficientNet-B0 is adapted for binary classification of cats and dogs.

### Workflow

1. Load pretrained EfficientNet-B0.
2. Freeze the pretrained feature extraction layers.
3. Replace the original classification layer.
4. Create custom cat-and-dog datasets using `ImageFolder`.
5. Apply image transformations and normalization.
6. Load data using PyTorch DataLoaders.
7. Perform forward propagation.
8. Calculate loss using `BCEWithLogitsLoss`.
9. Optimize the classifier using Adam.
10. Train the model for five epochs.
11. Evaluate the model on validation data.
12. Save the trained model using `torch.save()`.

### Custom Classifier

The original 1,000-class classifier is replaced with:

```python
model.classifier[1] = nn.Linear(1280, 1)
```

The updated classifier contains:
- Dropout with probability 0.2
- Linear layer with 1,280 input features and 1 output.

Only the classifier parameters are trainable in this implementation.

**Trainable parameters:** 1,281.

### Dataset Structure

```text
dataset/
├── train/
│   ├── cats/
│   └── dogs/
│
└── val/
    ├── cats/
    └── dogs/
```

Class mapping:

```text
cats -> 0
dogs -> 1
```

### Training Configuration

| Parameter | Value |
|---|---|
| Model | EfficientNet-B0 |
| Input size | 224 × 224 |
| Batch size | 2 |
| Epochs | 5 |
| Optimizer | Adam |
| Learning rate | 0.001 |
| Loss function | BCEWithLogitsLoss |
| Classification | Binary |

### Training Results

One recorded training run showed the following loss progression:

| Epoch | Training Loss |
|---|---:|
| 1 | 0.6376 |
| 2 | 0.6035 |
| 3 | 0.5283 |
| 4 | 0.5053 |
| 5 | 0.4434 |

The model was saved as:

```text
efficientnet_cat_dog.pth
```

## 7. Model Evaluation and Limitations

The validation run reported 100% accuracy.

However, the experiment used only two training images and two validation images. The validation images were copies of the training images.

Therefore, the reported accuracy is only a demonstration of the validation workflow. It does not indicate that the model can reliably classify unseen cat-and-dog images.

For meaningful evaluation, the model needs a larger and independent dataset with diverse training and validation images.

## 8. EfficientNet vs ResNet vs GoogLeNet

| Feature | GoogLeNet | ResNet | EfficientNet |
|---|---|---|---|
| Main concept | Inception modules | Residual learning | Compound scaling |
| Key block | Inception block | Residual block | MBConv |
| Important feature | Parallel convolutions | Skip connections | SE blocks |
| Activation | ReLU | ReLU | Swish/SiLU |
| Main advantage | Multi-scale feature extraction | Training deeper networks | Accuracy-efficiency balance |

## 9. How to Run

### Install Dependencies

```bash
pip install torch torchvision pillow
```

### Run Pretrained Image Classification

```bash
python efficientnet_load.py
```

### Run Transfer Learning

```bash
python transfer_learning.py
```

## 10. Learning Outcomes

- Understood EfficientNet architecture and compound scaling.
- Explored MBConv and Squeeze-and-Excitation blocks.
- Understood Swish/SiLU activation.
- Studied EfficientNet variants B0–B7.
- Loaded pretrained ImageNet weights.
- Implemented Top-5 image classification.
- Applied transfer learning to a custom binary classification task.
- Learned to freeze model layers and replace classification heads.
- Implemented training and validation workflows in PyTorch.
- Used BCEWithLogitsLoss and Adam optimizer.
- Saved trained model weights.
- Compared EfficientNet with ResNet and GoogLeNet.

## 11. Future Improvements

- Train using a larger cat-and-dog dataset.
- Use independent training, validation, and test datasets.
- Experiment with fine-tuning selected pretrained feature layers.
- Apply data augmentation to improve generalization.
- Compare accuracy, training time, and model size across architectures.
- Experiment with other EfficientNet variants.
