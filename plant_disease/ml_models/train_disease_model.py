
from pathlib import Path

import torch
import torch.nn as nn
from torch.utils.data import DataLoader, random_split
from torchvision import datasets, transforms, models
from torchvision.models import MobileNet_V3_Small_Weights


# ------------------------------------------------
# 1. PROJECT PATHS
# ------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

DATASET_PATH = BASE_DIR / "dataset"

MODEL_DIR = Path(__file__).resolve().parent / "saved_models"

MODEL_DIR.mkdir(parents=True, exist_ok=True)

MODEL_PATH = MODEL_DIR / "tomato_disease_model.pth"


# ------------------------------------------------
# 2. BASIC SETTINGS
# ------------------------------------------------

IMAGE_SIZE = 160
BATCH_SIZE = 16
EPOCHS = 5
LEARNING_RATE = 0.001

device = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)

print("Training device:", device)


# ------------------------------------------------
# 3. IMAGE TRANSFORMATION
# ------------------------------------------------

transform = transforms.Compose([
    transforms.Resize((IMAGE_SIZE, IMAGE_SIZE)),

    transforms.ToTensor(),

    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])


# ------------------------------------------------
# 4. LOAD DATASET
# ------------------------------------------------

dataset = datasets.ImageFolder(
    root=str(DATASET_PATH),
    transform=transform
)

class_names = dataset.classes

print("\nDisease categories:", class_names)
print("Total images:", len(dataset))

if len(class_names) != 3:
    raise ValueError(
        "Expected exactly 3 disease folders. Check dataset."
    )

if len(dataset) < 10:
    raise ValueError("Not enough images in dataset.")


# ------------------------------------------------
# 5. SPLIT DATASET
# ------------------------------------------------

train_size = int(0.8 * len(dataset))
validation_size = len(dataset) - train_size

generator = torch.Generator().manual_seed(42)

train_dataset, validation_dataset = random_split(
    dataset,
    [train_size, validation_size],
    generator=generator
)

train_loader = DataLoader(
    train_dataset,
    batch_size=BATCH_SIZE,
    shuffle=True,
    num_workers=0
)

validation_loader = DataLoader(
    validation_dataset,
    batch_size=BATCH_SIZE,
    shuffle=False,
    num_workers=0
)


# ------------------------------------------------
# 6. LOAD PRETRAINED MODEL
# ------------------------------------------------

weights = MobileNet_V3_Small_Weights.DEFAULT

model = models.mobilenet_v3_small(weights=weights)

# Freeze existing feature extraction layers
for parameter in model.features.parameters():
    parameter.requires_grad = False

# Replace final classifier layer for 3 categories
input_features = model.classifier[3].in_features

model.classifier[3] = nn.Linear(
    input_features,
    len(class_names)
)

model = model.to(device)


# ------------------------------------------------
# 7. LOSS FUNCTION AND OPTIMIZER
# ------------------------------------------------

criterion = nn.CrossEntropyLoss()

optimizer = torch.optim.Adam(
    model.classifier.parameters(),
    lr=LEARNING_RATE
)


# ------------------------------------------------
# 8. TRAINING
# ------------------------------------------------

for epoch in range(EPOCHS):

    model.train()

    running_loss = 0.0

    for images, labels in train_loader:

        images = images.to(device)
        labels = labels.to(device)

        optimizer.zero_grad()

        outputs = model(images)

        loss = criterion(outputs, labels)

        loss.backward()

        optimizer.step()

        running_loss += loss.item()

    average_loss = running_loss / len(train_loader)


    # --------------------------------------------
    # 9. VALIDATION
    # --------------------------------------------

    model.eval()

    correct = 0
    total = 0

    with torch.no_grad():

        for images, labels in validation_loader:

            images = images.to(device)
            labels = labels.to(device)

            outputs = model(images)

            _, predicted = torch.max(outputs, 1)

            total += labels.size(0)

            correct += (predicted == labels).sum().item()

    accuracy = 100 * correct / total

    print(
        f"Epoch [{epoch + 1}/{EPOCHS}] "
        f"Loss: {average_loss:.4f} "
        f"Validation Accuracy: {accuracy:.2f}%"
    )


# ------------------------------------------------
# 10. SAVE TRAINED MODEL
# ------------------------------------------------

torch.save(
    {
        "model_state_dict": model.state_dict(),
        "class_names": class_names,
        "image_size": IMAGE_SIZE
    },
    MODEL_PATH
)

print("\nTraining completed!")

print("Model saved at:", MODEL_PATH)
