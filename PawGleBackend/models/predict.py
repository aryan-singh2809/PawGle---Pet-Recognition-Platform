import os
import numpy as np
import cv2
import requests
from django.conf import settings
from PIL import Image
import io
import base64

# Hugging Face API Configuration
HUGGINGFACE_API_TOKEN = os.environ.get('HUGGINGFACE_API_TOKEN', '')
HUGGINGFACE_MODEL_URL = os.environ.get('HUGGINGFACE_MODEL_URL', 'https://api-inference.huggingface.co/models/YOUR_USERNAME/pawgle-pet-model')

# Headers for Hugging Face API
def get_headers():
    return {"Authorization": f"Bearer {HUGGINGFACE_API_TOKEN}"}


def preprocess_image(image):
    """Preprocess image for the model"""
    try:
        # Resize to the expected input size
        resized = cv2.resize(image, (224, 224))
        # Convert to RGB if it's in BGR format
        if len(resized.shape) == 3 and resized.shape[2] == 3:
            resized = cv2.cvtColor(resized, cv2.COLOR_BGR2RGB)
        # Convert to float and normalize
        img_array = resized.astype(np.float32) / 255.0
        return img_array
    except Exception as e:
        print(f"Error preprocessing image: {e}")
        return None


def image_to_base64(image):
    """Convert numpy image to base64 string"""
    try:
        # Convert BGR to RGB if needed
        if len(image.shape) == 3 and image.shape[2] == 3:
            image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        
        # Convert to PIL Image
        pil_image = Image.fromarray(image)
        
        # Save to bytes
        buffer = io.BytesIO()
        pil_image.save(buffer, format='JPEG')
        buffer.seek(0)
        
        # Encode to base64
        return base64.b64encode(buffer.read()).decode('utf-8')
    except Exception as e:
        print(f"Error converting image to base64: {e}")
        return None


def extract_features(image):
    """
    Extract features from an image using Hugging Face hosted model.
    Falls back to local feature extraction if API is unavailable.
    """
    if not HUGGINGFACE_API_TOKEN or not HUGGINGFACE_MODEL_URL:
        print("Hugging Face not configured, using local feature extraction")
        return extract_features_local(image)
    
    try:
        # Preprocess the image
        preprocessed = preprocess_image(image)
        if preprocessed is None:
            return None
        
        # Convert to base64 for API
        img_base64 = image_to_base64(image)
        if img_base64 is None:
            return extract_features_local(image)
        
        # Call Hugging Face API
        response = requests.post(
            HUGGINGFACE_MODEL_URL,
            headers=get_headers(),
            json={"inputs": img_base64},
            timeout=30
        )
        
        if response.status_code == 200:
            result = response.json()
            # Extract embeddings from response
            if isinstance(result, list) and len(result) > 0:
                embeddings = np.array(result[0] if isinstance(result[0], list) else result)
                # Normalize embeddings
                normalized = embeddings / (np.linalg.norm(embeddings) + 1e-7)
                return normalized.flatten().tolist()
        else:
            print(f"Hugging Face API error: {response.status_code} - {response.text}")
            return extract_features_local(image)
            
    except requests.exceptions.Timeout:
        print("Hugging Face API timeout, using local extraction")
        return extract_features_local(image)
    except Exception as e:
        print(f"Error with Hugging Face API: {e}")
        return extract_features_local(image)


def extract_features_local(image):
    """
    Local feature extraction fallback using image histogram and color features.
    This is a simpler approach when ML model is not available.
    """
    try:
        # Resize image
        resized = cv2.resize(image, (224, 224))
        
        # Convert to RGB
        if len(resized.shape) == 3 and resized.shape[2] == 3:
            rgb_image = cv2.cvtColor(resized, cv2.COLOR_BGR2RGB)
        else:
            rgb_image = resized
        
        features = []
        
        # Color histogram features (for each channel)
        for i in range(3):
            hist = cv2.calcHist([rgb_image], [i], None, [64], [0, 256])
            hist = hist.flatten() / hist.sum()  # Normalize
            features.extend(hist.tolist())
        
        # Add texture features using Laplacian
        gray = cv2.cvtColor(rgb_image, cv2.COLOR_RGB2GRAY)
        laplacian = cv2.Laplacian(gray, cv2.CV_64F)
        features.append(float(laplacian.var()))
        
        # Add edge features
        edges = cv2.Canny(gray, 100, 200)
        features.append(float(edges.mean()))
        
        # Normalize the feature vector
        features = np.array(features)
        normalized = features / (np.linalg.norm(features) + 1e-7)
        
        return normalized.tolist()
        
    except Exception as e:
        print(f"Error in local feature extraction: {e}")
        return None


def compare_features(features1, features2):
    """Compare two feature vectors and return similarity score"""
    try:
        if not features1 or not features2:
            return 0.0

        f1, f2 = np.array(features1), np.array(features2)
        if f1.size == 0 or f2.size == 0:
            return 0.0
        
        # Handle different feature lengths
        if f1.size != f2.size:
            # Pad the shorter one or use minimum length
            min_len = min(f1.size, f2.size)
            f1 = f1[:min_len]
            f2 = f2[:min_len]

        # Compute cosine similarity
        similarity = np.dot(f1, f2) / (np.linalg.norm(f1) * np.linalg.norm(f2) + 1e-7)
        return float(max(0.0, min(1.0, similarity)))  # Clamp between 0 and 1
        
    except Exception as e:
        print(f"Error comparing features: {e}")
        return 0.0
