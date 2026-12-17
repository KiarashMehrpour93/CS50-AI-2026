"""Create synthetic images for a loader smoke test; not real traffic signs."""
import argparse
from pathlib import Path
import cv2
import numpy as np

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="sample_data")
    parser.add_argument("--images-per-class", type=int, default=4)
    args = parser.parse_args()
    if args.images_per_class < 1:
        parser.error("--images-per-class must be positive")
    root = Path(args.output)
    for label in (0, 1):
        folder = root / str(label)
        folder.mkdir(parents=True, exist_ok=True)
        for index in range(args.images_per_class):
            image = np.zeros((60, 60, 3), dtype=np.uint8)
            if label == 0:
                cv2.circle(image, (30, 30), 18 + index % 3, (0, 0, 255), -1)
            else:
                cv2.rectangle(image, (12 + index % 3, 12), (48, 48), (255, 0, 0), -1)
            cv2.putText(image, str(label), (23, 36), cv2.FONT_HERSHEY_SIMPLEX,
                        0.7, (255, 255, 255), 2)
            cv2.imwrite(str(folder / f"sample_{index}.png"), image)
    print(f"Created synthetic loader-test images in {root.resolve()}")
    print("Not GTSRB: do not use these images to report model accuracy.")

if __name__ == "__main__":
    main()
