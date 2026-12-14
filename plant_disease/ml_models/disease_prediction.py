
from pathlib import Path

import torch
import torch.nn as nn

from PIL import Image
from torchvision import models, transforms


# -----------------------------------------
# 1. MODEL LOCATION
# -----------------------------------------

BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = (
    BASE_DIR / "saved_models" / "tomato_disease_model.pth"
)


# -----------------------------------------
# 2. DEVICE
# -----------------------------------------

DEVICE = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)


# -----------------------------------------
# 3. IMAGE SIZE
# -----------------------------------------

IMAGE_SIZE = 160


# -----------------------------------------
# 4. IMAGE TRANSFORMATION
# -----------------------------------------

image_transform = transforms.Compose([
    transforms.Resize((IMAGE_SIZE, IMAGE_SIZE)),
    transforms.ToTensor(),

    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])


# -----------------------------------------
# 5. LOAD TRAINED MODEL
# -----------------------------------------

def load_disease_model():

    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            f"Trained model not found: {MODEL_PATH}"
        )

    checkpoint = torch.load(
        MODEL_PATH,
        map_location=DEVICE,
        weights_only=True
    )

    class_names = checkpoint["class_names"]

    model = models.mobilenet_v3_small(weights=None)

    input_features = model.classifier[3].in_features

    model.classifier[3] = nn.Linear(
        input_features,
        len(class_names)
    )

    model.load_state_dict(
        checkpoint["model_state_dict"]
    )

    model.to(DEVICE)
    model.eval()

    return model, class_names


# -----------------------------------------
# 6. PREDICT DISEASE
# -----------------------------------------

def predict_disease(image_path):

    model, class_names = load_disease_model()

    image = Image.open(image_path).convert("RGB")

    image_tensor = image_transform(image)

    image_tensor = image_tensor.unsqueeze(0).to(DEVICE)

    with torch.no_grad():

        outputs = model(image_tensor)

        probabilities = torch.softmax(outputs, dim=1)

        confidence, predicted_index = torch.max(
            probabilities, dim=1
        )

    predicted_class = class_names[
        predicted_index.item()
    ]

    confidence_percentage = (
        confidence.item() * 100
    )

    readable_name = (
        predicted_class
        .replace("___", " - ")
        .replace("_", " ")
    )

    return {
        "disease": readable_name,
        "confidence": round(confidence_percentage, 2)
    }
