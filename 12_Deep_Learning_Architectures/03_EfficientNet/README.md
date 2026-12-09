\# EfficientNet – Image Classification using PyTorch



\## 1. Overview



This project demonstrates image classification using the pretrained EfficientNet-B0 architecture with PyTorch and Torchvision.



EfficientNet is a convolutional neural network (CNN) architecture that uses compound scaling to balance network depth, width, and image resolution for improved efficiency.



\## 2. Architecture



EfficientNet-B0 consists of:



\- Stem convolution layer

\- MBConv (Mobile Inverted Bottleneck Convolution) blocks

\- Squeeze-and-Excitation (SE) blocks

\- Swish (SiLU) activation

\- Global Average Pooling

\- Fully connected classification layer



\*\*Model Details:\*\*

\- Model: EfficientNet-B0

\- Parameters: 5,288,548

\- Input resolution: 224 × 224

\- Pretrained dataset: ImageNet

\- Number of output classes: 1,000



\## 3. Technologies Used



\- Python

\- PyTorch

\- Torchvision

\- Pillow (PIL)



\## 4. Project Structure



```text

03\_EfficientNet/

│

├── images/

│   └── dog.png

│

├── efficientnet\_load.py

├── sample\_output.txt

└── README.md

```



\## 5. Implementation Steps



1\. Import the required libraries.

2\. Load pretrained EfficientNet-B0 weights.

3\. Set the model to evaluation mode.

4\. Load the input image.

5\. Preprocess and convert the image into a tensor.

6\. Pass the image through EfficientNet-B0.

7\. Apply Softmax to convert logits into probabilities.

8\. Extract and display the Top-5 predictions.



\## 6. How to Run



Install the dependencies:



```bash

pip install torch torchvision pillow

```



Run the Python script:



```bash

python efficientnet\_load.py

```



\## 7. Sample Output



```text

EfficientNet-B0 Image Classification



Top 5 Predictions:

\----------------------

Samoyed: 27.76%

Eskimo dog: 20.40%

Siberian husky: 5.61%

white wolf: 4.74%

Great Pyrenees: 4.19%

```



\## 8. Learning Outcomes



\- Understood EfficientNet-B0 architecture.

\- Explored MBConv and Squeeze-and-Excitation blocks.

\- Understood compound scaling.

\- Loaded and used pretrained ImageNet weights.

\- Performed image preprocessing and feature extraction.

\- Implemented Top-5 image classification using PyTorch.



\## 9. Future Work



\- Implement transfer learning and fine-tuning.

\- Compare EfficientNet with ResNet and GoogLeNet.

\- Evaluate model performance and computational efficiency.



