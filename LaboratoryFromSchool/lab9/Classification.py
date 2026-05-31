import torch
from torchvision import transforms
from PIL import Image
import requests
import json

class Classification:
    model = torch.hub.load('pytorch/vision:v0.10.0', 'resnet50', pretrained=True)
    model.eval()

    labels_url = 'https://raw.githubusercontent.com/anishathalye/imagenet-simple-labels/master/imagenet-simple-labels.json'
    labels = json.loads(requests.get(labels_url).text)

    preprocess = transforms.Compose([
        transforms.Resize(256),
        transforms.CenterCrop(224),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
    ])

    @staticmethod
    def load_image(image: Image) -> torch.Tensor:
        img_tensor = Classification.preprocess(image)
        return img_tensor.unsqueeze(0)

    @staticmethod
    def classify(img_tensor: torch.Tensor) -> dict:
        with torch.no_grad():
            output = Classification.model(img_tensor)
            probabilities = torch.nn.functional.softmax(output[0], dim=0)
            prediction = torch.argmax(probabilities).item()
            confidence = probabilities[prediction].item()
        class_name = Classification.labels[prediction]
        return {'class': class_name, 'confidence': confidence}
