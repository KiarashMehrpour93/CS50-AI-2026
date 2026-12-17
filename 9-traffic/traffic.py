"""Convolutional neural network for traffic-sign classification."""
import os
import sys

import cv2
import numpy as np
from sklearn.model_selection import train_test_split

IMG_WIDTH = 30
IMG_HEIGHT = 30
NUM_CATEGORIES = 43
EPOCHS = 10


def load_data(data_dir):
    """Load traffic-sign images and labels from class folders 0 through 42."""
    images, labels = [], []
    if not os.path.isdir(data_dir):
        raise ValueError(f"Dataset directory does not exist: {data_dir}")

    for label in range(NUM_CATEGORIES):
        folder = os.path.join(data_dir, str(label))
        if not os.path.isdir(folder):
            continue
        for name in sorted(os.listdir(folder)):
            path = os.path.join(folder, name)
            if not os.path.isfile(path):
                continue
            image = cv2.imread(path)
            if image is None:
                continue
            image = cv2.resize(image, (IMG_WIDTH, IMG_HEIGHT))
            image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            images.append(image)
            labels.append(label)

    if not images:
        raise ValueError(
            f"No readable traffic-sign images found in {data_dir}. "
            "Expected image files inside class folders 0 through 42."
        )
    return images, labels


def get_model():
    """Build and compile a convolutional neural network."""
    import tensorflow as tf
    from tensorflow.keras import layers, models

    model = models.Sequential([
        layers.Input(shape=(IMG_HEIGHT, IMG_WIDTH, 3)),
        layers.Rescaling(1.0 / 255),
        layers.Conv2D(32, (3, 3), activation="relu"),
        layers.MaxPooling2D(),
        layers.Conv2D(64, (3, 3), activation="relu"),
        layers.MaxPooling2D(),
        layers.Flatten(),
        layers.Dense(128, activation="relu"),
        layers.Dropout(0.3),
        layers.Dense(NUM_CATEGORIES, activation="softmax")
    ])
    model.compile(
        optimizer="adam",
        loss="sparse_categorical_crossentropy",
        metrics=["accuracy"]
    )
    return model


def main():
    if len(sys.argv) not in (2, 3):
        sys.exit("Usage: python traffic.py data_directory [model.h5]")

    try:
        images, labels = load_data(sys.argv[1])
    except (OSError, ValueError) as error:
        sys.exit(str(error))

    x = np.asarray(images, dtype=np.uint8)
    y = np.asarray(labels, dtype=np.int64)
    if len(set(y.tolist())) < 2:
        sys.exit("At least two different traffic-sign classes are required.")

    _, counts = np.unique(y, return_counts=True)
    stratify = y if counts.min() >= 2 else None
    try:
        x_train, x_test, y_train, y_test = train_test_split(
            x, y, test_size=0.4, random_state=42, stratify=stratify
        )
    except ValueError as error:
        sys.exit(f"Could not split dataset: {error}")

    model = get_model()
    model.fit(
        x_train, y_train, epochs=EPOCHS,
        validation_data=(x_test, y_test)
    )
    print("Test loss, accuracy:", model.evaluate(x_test, y_test))
    if len(sys.argv) == 3:
        model.save(sys.argv[2])


if __name__ == "__main__":
    main()
