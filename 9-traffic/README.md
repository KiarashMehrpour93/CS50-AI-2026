# Traffic Sign Classification

This project classifies German traffic-sign images into 43 categories with a convolutional neural network. The data loader uses OpenCV to read each image, resize it to 30 × 30 pixels, convert it to RGB, and pair it with the numeric folder label. The model normalizes pixel values, applies two convolution/max-pooling stages, then uses a dense hidden layer and dropout before the 43-class softmax output.

## Design and experiment notes

The current architecture is a compact baseline: two convolutional blocks allow the network to learn local visual patterns, while dropout is included to reduce overfitting. The model uses Adam and sparse categorical cross-entropy because each image has one integer class label. These are design choices, not a claim that a full GTSRB training run has already been measured. After training locally, add the actual test accuracy, loss, training time, and any changes you tried (for example filter counts, dropout rate, or image size) here. Do not report estimated accuracy as an experimental result.

## Data

Download the official GTSRB dataset separately and place the extracted `gtsrb/` directory here. It must contain folders `0` through `42`, with image files inside each class folder. The full dataset is large and should not be committed to Git.

## Install and run

```bash
python -m pip install -r requirements.txt
python traffic.py gtsrb
```

Optionally save the trained model:

```bash
python traffic.py gtsrb traffic_model.keras
```

Official 2024 check50: `check50 ai50/projects/2024/x/traffic`.
