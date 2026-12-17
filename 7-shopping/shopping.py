"""K-nearest-neighbor classifier for online shopping purchase prediction."""
import csv
import sys
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "June", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def load_data(filename):
    evidence, labels = [], []
    with open(filename, encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        required = {
            "Administrative", "Administrative_Duration", "Informational",
            "Informational_Duration", "ProductRelated", "ProductRelated_Duration",
            "BounceRates", "ExitRates", "PageValues", "SpecialDay", "Month",
            "OperatingSystems", "Browser", "Region", "TrafficType",
            "VisitorType", "Weekend", "Revenue"
        }
        if not reader.fieldnames or not required.issubset(reader.fieldnames):
            raise ValueError("CSV is missing one or more required shopping columns.")

        for line, row in enumerate(reader, start=2):
            try:
                month = MONTHS.index(row["Month"])
                values = [
                    int(row["Administrative"]),
                    float(row["Administrative_Duration"]),
                    int(row["Informational"]),
                    float(row["Informational_Duration"]),
                    int(row["ProductRelated"]),
                    float(row["ProductRelated_Duration"]),
                    float(row["BounceRates"]),
                    float(row["ExitRates"]),
                    float(row["PageValues"]),
                    float(row["SpecialDay"]),
                    month,
                    int(row["OperatingSystems"]),
                    int(row["Browser"]),
                    int(row["Region"]),
                    int(row["TrafficType"]),
                    int(row["VisitorType"] == "Returning_Visitor"),
                    int(row["Weekend"].upper() == "TRUE")
                ]
                label_text = row["Revenue"].strip().upper()
                if label_text not in {"TRUE", "FALSE"}:
                    raise ValueError("Revenue must be TRUE or FALSE.")
                if not all(value == value and abs(value) != float("inf") for value in values):
                    raise ValueError("Feature values must be finite.")
                evidence.append(values)
                labels.append(int(label_text == "TRUE"))
            except (ValueError, TypeError) as error:
                raise ValueError(f"Invalid CSV data on line {line}: {error}") from error

    if not evidence:
        raise ValueError("CSV contains no shopping records.")
    return evidence, labels


def train_model(evidence, labels):
    if len(evidence) == 0 or len(evidence) != len(labels):
        raise ValueError("Evidence and labels must be non-empty and have equal length.")
    model = KNeighborsClassifier(n_neighbors=1)
    model.fit(evidence, labels)
    return model


def evaluate(labels, predictions):
    if len(labels) != len(predictions) or len(labels) == 0:
        raise ValueError("Labels and predictions must be non-empty and equal in length.")
    tn, fp, fn, tp = confusion_matrix(labels, predictions, labels=[0, 1]).ravel()
    sensitivity = tp / (tp + fn) if tp + fn else 0
    specificity = tn / (tn + fp) if tn + fp else 0
    return sensitivity, specificity


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python shopping.py data.csv")
    try:
        evidence, labels = load_data(sys.argv[1])
        if len(set(labels)) < 2:
            sys.exit("Dataset must contain both purchase and non-purchase examples.")
        x_train, x_test, y_train, y_test = train_test_split(
            evidence, labels, test_size=0.4, random_state=42, stratify=labels
        )
        model = train_model(x_train, y_train)
        sensitivity, specificity = evaluate(y_test, model.predict(x_test))
        print(f"Correct: {sum(a == b for a, b in zip(y_test, model.predict(x_test))) / len(y_test):.2%}")
        print(f"Incorrect: {sum(a != b for a, b in zip(y_test, model.predict(x_test))) / len(y_test):.2%}")
        print(f"Sensitivity: {sensitivity:.2%}")
        print(f"Specificity: {specificity:.2%}")
    except (OSError, ValueError) as error:
        sys.exit(str(error))


if __name__ == "__main__":
    main()
