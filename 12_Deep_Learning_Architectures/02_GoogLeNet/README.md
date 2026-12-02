\# GoogLeNet (Inception v1)



\## 1. Overview



GoogLeNet, also known as Inception v1, is a Convolutional Neural Network (CNN) introduced by Google in 2014.



It uses Inception modules to extract features at multiple scales through parallel convolution and pooling branches.



\## 2. Key Architectural Concepts



\- 22 learnable layers

\- 9 Inception modules

\- Parallel 1×1 and 3×3 convolution branches

\- Pooling branch followed by 1×1 convolution

\- 1×1 convolutions for dimensionality reduction

\- Auxiliary classifiers for additional supervision during training

\- Global Average Pooling before the final classifier



\## 3. Practical Implementations



\### A. Pretrained Image Classification

File: `googlenet\_prediction.py`



\- Loaded pretrained GoogLeNet ImageNet weights.

\- Preprocessed an input image.

\- Performed image classification.

\- Displayed Top-5 predictions and confidence scores.



\### B. Architecture Inspection

File: `googlenet\_architecture.py`



\- Inspected the GoogLeNet architecture.

\- Explored its layers and model parameters.



\### C. Inception Module Analysis

File: `inception\_details.py`



\- Inspected all four branches of Inception 3a.

\- Verified branch output dimensions.

\- Implemented channel-wise concatenation.

\- Inspected auxiliary classifiers.

\- Compared training and evaluation outputs.

\- Examined the final classification layers.



\### D. Final Classifier

File: `googlenet\_classifier.py`



\- Implemented the final image classification pipeline.

\- Generated Top-5 ImageNet predictions.



\## 4. Inception 3a Output Verification



Input tensor: `(1, 192, 28, 28)`



| Branch | Output Shape |

|---|---|

| Branch 1 | `(1, 64, 28, 28)` |

| Branch 2 | `(1, 128, 28, 28)` |

| Branch 3 | `(1, 32, 28, 28)` |

| Branch 4 | `(1, 32, 28, 28)` |

| Final Output | `(1, 256, 28, 28)` |



The four branch outputs are concatenated along the channel dimension.



\## 5. Auxiliary Classifier Verification



\- Two auxiliary classifiers were inspected.

\- Training mode produced three outputs: one main and two auxiliary.

\- Evaluation mode produced only the main output.

\- Each classifier produced 1,000 ImageNet class scores.



\## 6. Final Classification Results



\*\*Input Image:\*\* `dog.jpg`



| Rank | Prediction | Confidence |

|---|---|---:|

| 1 | Samoyed | 93.78% |

| 2 | Pomeranian | 0.83% |

| 3 | Great Pyrenees | 0.56% |

| 4 | Arctic fox | 0.55% |

| 5 | White wolf | 0.47% |



\## 7. Technologies Used



\- Python

\- PyTorch

\- Torchvision

\- Pillow



\## 8. How to Run



Install dependencies:



```bash

pip install torch torchvision pillow

```



Run the prediction script:



```bash

python googlenet\_prediction.py

```



\## 9. Learning Outcomes



\- Understood the GoogLeNet architecture and Inception modules.

\- Explored parallel convolution branches and feature concatenation.

\- Verified tensor dimensions using PyTorch.

\- Understood auxiliary classifiers and their role during training.

\- Explored global average pooling, dropout and fully connected layers.

\- Implemented pretrained image classification using transfer learning.

