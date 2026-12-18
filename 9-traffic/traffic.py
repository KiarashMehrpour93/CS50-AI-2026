"""Convolutional neural network for traffic-sign classification.

The image folders follow the CS50 AI Traffic assignment layout (one folder
per class). Training, validation, and final test data are split independently.
"""
import os
import sys

import cv2
import numpy as np

IMG_WIDTH = 30
IMG_HEIGHT = 30
NUM_CATEGORIES = 43
EPOCHS = 10
RANDOM_SEED = 42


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


def split_dataset(images, labels, seed=RANDOM_SEED):
    """Return disjoint train/validation/test arrays using deterministic splits.

    For classes with at least three examples, reserve at least one example in
    each split. Classes with fewer than three examples remain in training only;
    this avoids pretending that a one- or two-example class can support both
    model development and an independent final evaluation.
    """
    if len(images) != len(labels):
        raise ValueError("images and labels must have the same length")
    if len(labels) < 3:
        raise ValueError("At least three images are required for three-way splitting")

    rng = np.random.default_rng(seed)
    by_class = {}
    for index, label in enumerate(labels):
        by_class.setdefault(int(label), []).append(index)

    train_indices, validation_indices, test_indices = [], [], []
    for label in sorted(by_class):
        indices = np.asarray(by_class[label], dtype=int)
        rng.shuffle(indices)
        count = len(indices)

        if count < 3:
            train_indices.extend(indices.tolist())
            continue

        # Start with one example per split, then allocate the remainder
        # approximately 60/20/20 without allowing an empty split for this class.
        train_count = max(1, int(round(count * 0.6)))
        validation_count = max(1, int(round(count * 0.2)))
        test_count = count - train_count - validation_count
        if test_count < 1:
            test_count = 1
            if train_count >= validation_count and train_count > 1:
                train_count -= 1
            elif validation_count > 1:
                validation_count -= 1

        train_indices.extend(indices[:train_count].tolist())
        validation_indices.extend(
            indices[train_count:train_count + validation_count].tolist()
        )
        test_indices.extend(indices[train_count + validation_count:].tolist())

    if not validation_indices or not test_indices:
        raise ValueError(
            "Insufficient samples for non-empty validation and test sets. "
            "Each evaluated class needs at least three images."
        )

    rng.shuffle(train_indices)
    rng.shuffle(validation_indices)
    rng.shuffle(test_indices)

    x = np.asarray(images, dtype=np.uint8)
    y = np.asarray(labels, dtype=np.int64)
    return (
        (x[train_indices], y[train_indices]),
        (x[validation_indices], y[validation_indices]),
        (x[test_indices], y[test_indices]),
    )


def get_model():
    """Build and compile a convolutional neural network."""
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


def train_and_evaluate(model, training, validation, test, epochs=EPOCHS):
    """Train using validation data, then evaluate once on the held-out test set."""
    x_train, y_train = training
    x_validation, y_validation = validation
    x_test, y_test = test

    model.fit(
        x_train,
        y_train,
        epochs=epochs,
        validation_data=(x_validation, y_validation)
    )
    return model.evaluate(x_test, y_test, verbose=0)


def main():
    if len(sys.argv) not in (2, 3):
        sys.exit("Usage: python traffic.py data_directory [model.h5]")

    try:
        images, labels = load_data(sys.argv[1])
        training, validation, test = split_dataset(images, labels)
    except (OSError, ValueError) as error:
        sys.exit(str(error))

    train_classes = set(training[1].tolist())
    all_classes = set(labels)
    limited = sorted(all_classes - train_classes)
    # A class with fewer than three samples cannot safely populate all splits.
    if limited:
        print(f"Warning: classes absent from training data: {limited}")
    rare = sorted(label for label in all_classes
                  if sum(value == label for value in labels) < 3)
    if rare:
        print(
            "Warning: classes with fewer than three samples are training-only: "
            f"{rare}"
        )

    model = get_model()
    test_loss, test_accuracy = train_and_evaluate(
        model, training, validation, test
    )
    print(f"Test loss: {test_loss:.4f}")
    print(f"Test accuracy: {test_accuracy:.4f}")

    if len(sys.argv) == 3:
        model.save(sys.argv[2])


if __name__ == "__main__":
    main()
