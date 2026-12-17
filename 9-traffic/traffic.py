"""Convolutional neural network for traffic-sign classification."""
import os
import sys
import numpy as np
from PIL import Image, UnidentifiedImageError
from sklearn.model_selection import train_test_split

IMG_WIDTH = 30
IMG_HEIGHT = 30
NUM_CATEGORIES = 43
EPOCHS = 10


def load_data(data_dir):
    """Load images from class folders named 0 through 42."""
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
            try:
                with Image.open(path) as image:
                    image = image.convert("RGB").resize((IMG_WIDTH, IMG_HEIGHT))
                    images.append(np.asarray(image, dtype=np.uint8))
                    labels.append(label)
            except (OSError, UnidentifiedImageError):
                # Ignore non-image files and damaged images.
                continue

    if not images:
        return np.empty((0, IMG_HEIGHT, IMG_WIDTH, 3), dtype=np.uint8), np.array([], dtype=np.int64)
    return np.stack(images), np.asarray(labels, dtype=np.int64)


def get_model():
    """Build and compile the CNN. TensorFlow is imported only when needed."""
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
    if len(sys.argv) != 2:
        sys.exit("Usage: python traffic.py data_directory")
    try:
        x, y = load_data(sys.argv[1])
    except ValueError as error:
        sys.exit(str(error))

    if len(x) == 0:
        sys.exit("No images found. Expected class folders 0 through 42.")
    if len(set(y.tolist())) < 2:
        sys.exit("At least two different traffic-sign classes are required.")

    # Stratification preserves class proportions when every class has
    # enough examples; fall back safely for tiny demonstration datasets.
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
    model.save("traffic_model.keras")


if __name__ == "__main__":
    main()
