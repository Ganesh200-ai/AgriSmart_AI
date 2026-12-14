
from pathlib import Path
import sys

import torch
from torch.utils.data import DataLoader
from torchvision import datasets

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)


# -----------------------------------------
# 1. PROJECT LOCATION
# -----------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

sys.path.insert(0, str(PROJECT_ROOT))


# -----------------------------------------
# 2. IMPORT YOUR EXISTING PREDICTION CODE
# -----------------------------------------

from plant_disease.ml_models.disease_prediction import (
    load_disease_model,
    image_transform,
    DEVICE
)


# -----------------------------------------
# 3. TEST DATASET LOCATION
# -----------------------------------------

TEST_DIR = PROJECT_ROOT / "plant_disease" / "test_dataset"


# -----------------------------------------
# 4. CHECK TEST FOLDER
# -----------------------------------------

if not TEST_DIR.exists():
    raise FileNotFoundError(
        f"Test dataset folder not found: {TEST_DIR}"
    )


# -----------------------------------------
# 5. LOAD TEST IMAGES
# -----------------------------------------

test_dataset = datasets.ImageFolder(
    root=str(TEST_DIR),
    transform=image_transform
)

if len(test_dataset) == 0:
    raise ValueError("No test images found in test_dataset.")

print("Test images found:", len(test_dataset))
print("Test categories:", test_dataset.classes)


# -----------------------------------------
# 6. LOAD TRAINED MODEL
# -----------------------------------------

model, class_names = load_disease_model()

print("Model categories:", class_names)


# -----------------------------------------
# 7. VERIFY CATEGORY ORDER
# -----------------------------------------

if test_dataset.classes != class_names:
    raise ValueError(
        "Test folder categories do not match model class names.\n"
        f"Test categories: {test_dataset.classes}\n"
        f"Model categories: {class_names}"
    )


# -----------------------------------------
# 8. CREATE DATA LOADER
# -----------------------------------------

test_loader = DataLoader(
    test_dataset,
    batch_size=16,
    shuffle=False,
    num_workers=0
)


# -----------------------------------------
# 9. EVALUATE MODEL
# -----------------------------------------

actual_labels = []
predicted_labels = []

model.eval()

with torch.no_grad():

    for images, labels in test_loader:

        images = images.to(DEVICE)

        outputs = model(images)

        predictions = torch.argmax(
            outputs,
            dim=1
        )

        actual_labels.extend(labels.tolist())

        predicted_labels.extend(
            predictions.cpu().tolist()
        )


# -----------------------------------------
# 10. CALCULATE ACCURACY
# -----------------------------------------

accuracy = accuracy_score(
    actual_labels,
    predicted_labels
)

print("\n========== MODEL ACCURACY ==========")

print(
    f"Accuracy: {accuracy * 100:.2f}%"
)


# -----------------------------------------
# 11. CLASSIFICATION REPORT
# -----------------------------------------

print("\n========== CLASSIFICATION REPORT ==========")

print(
    classification_report(
        actual_labels,
        predicted_labels,
        labels=list(range(len(class_names))),
        target_names=class_names,
        zero_division=0
    )
)


# -----------------------------------------
# 12. CONFUSION MATRIX
# -----------------------------------------

print("\n========== CONFUSION MATRIX ==========")

matrix = confusion_matrix(
    actual_labels,
    predicted_labels,
    labels=list(range(len(class_names)))
)

print(matrix)


# -----------------------------------------
# 13. CORRECT AND INCORRECT PREDICTIONS
# -----------------------------------------

correct = sum(
    actual == predicted
    for actual, predicted in zip(
        actual_labels,
        predicted_labels
    )
)

incorrect = len(actual_labels) - correct

print("\n========== FINAL RESULTS ==========")

print("Total images:", len(actual_labels))
print("Correct predictions:", correct)
print("Incorrect predictions:", incorrect)

print("\nEvaluation completed.")
