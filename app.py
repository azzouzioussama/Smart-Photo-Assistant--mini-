#!/usr/bin/env python3
"""
# Smart Photo Assistant (mini)

A simple web app for analyzing photos using computer vision and AI.

## How to run:
```
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt  # or: pip install gradio pillow numpy opencv-python-headless transformers torch python-dotenv

# Set your Hugging Face token (required for BLIP model access)
# Method 1: Copy and edit the .env file
cp .env.example .env
# Then edit the .env file with your token

# Method 2: Or set as an environment variable
export HF_TOKEN=your_huggingface_token_here

python app.py
```

## Features:
- Automatic image captioning using a small AI model
- Basic photo quality analysis (brightness, exposure, sharpness)
- Simple advice based on photo quality issues
"""

import os
import cv2
import numpy as np
import gradio as gr
from PIL import Image
from typing import Dict, List, Tuple, Any
from transformers import pipeline
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# -----------------------------------------------------------------------------
# CONSTANTS - Easy to tweak thresholds
# -----------------------------------------------------------------------------

# Thresholds for image quality analysis
UNDEREXPOSED_THRESHOLD = 90     # Mean luminance below this value may indicate underexposure
OVEREXPOSED_THRESHOLD = 165     # Mean luminance above this value may indicate overexposure
LOW_CLIP_THRESHOLD = 0.05       # % of pixels near black that indicates clipping in shadows
HIGH_CLIP_THRESHOLD = 0.05      # % of pixels near white that indicates clipping in highlights
SHARPNESS_THRESHOLD = 120.0     # Variance of Laplacian below this suggests blurriness

# -----------------------------------------------------------------------------
# CORE FUNCTIONS
# -----------------------------------------------------------------------------

def generate_caption(pil_image) -> str:
    """
    Generate a caption for the given image using a pre-trained model.
    
    Args:
        pil_image: A PIL Image object
        
    Returns:
        str: A text caption describing the image
    """
    try:
        # Get Hugging Face token from environment variable
        hf_token = os.environ.get("HF_TOKEN")
        
        if not hf_token:
            print("Error: HF_TOKEN environment variable is not set.")
            return "Unable to generate caption: Hugging Face token is missing. Please add your HF_TOKEN to the .env file or set it as an environment variable."
            
        # Initialize the captioning model (will download weights on first run)
        captioner = pipeline(
            "image-to-text", 
            model="Salesforce/blip-image-captioning-base",
            token=hf_token  # Pass token for authentication
        )
        
        # Generate the caption
        result = captioner(pil_image)
        
        # Extract and return the caption text
        return result[0]['generated_text']
    except Exception as e:
        print(f"Error generating caption: {e}")
        if "401 Client Error: Unauthorized" in str(e):
            return "Unable to generate caption: Invalid Hugging Face token. Please check your HF_TOKEN in the .env file."
        return "Unable to generate caption for this image. Make sure you have set a valid HF_TOKEN environment variable."


def compute_metrics(pil_image) -> Dict[str, float]:
    """
    Compute image quality metrics using OpenCV.
    
    Args:
        pil_image: A PIL Image object
        
    Returns:
        dict: Dictionary containing brightness, exposure, and sharpness metrics
    """
    # Convert PIL image to OpenCV format (RGB to BGR)
    cv_image = cv2.cvtColor(np.array(pil_image), cv2.COLOR_RGB2BGR)
    
    # Convert to grayscale for some calculations
    gray = cv2.cvtColor(cv_image, cv2.COLOR_BGR2GRAY)
    
    # Calculate mean luminance (brightness)
    mean_luma = np.mean(gray)
    
    # Calculate percent of pixels clipped in shadows (near black)
    low_clip = np.sum(gray < 10) / gray.size
    
    # Calculate percent of pixels clipped in highlights (near white)
    high_clip = np.sum(gray > 245) / gray.size
    
    # Calculate sharpness using Laplacian variance (lower = blurrier)
    laplacian = cv2.Laplacian(gray, cv2.CV_64F)
    laplacian_var = laplacian.var()
    
    # Return all metrics in a dictionary
    return {
        "mean_luma": round(mean_luma, 2),
        "low_clip": round(low_clip, 4),
        "high_clip": round(high_clip, 4),
        "laplacian_var": round(laplacian_var, 2)
    }


def detect_defects(metrics: Dict[str, float]) -> List[str]:
    """
    Detect image quality issues based on the computed metrics.
    
    Args:
        metrics: Dictionary of image metrics from compute_metrics()
        
    Returns:
        list: List of detected quality issues as strings
    """
    defects = []
    
    # Check for underexposure
    if metrics["mean_luma"] < UNDEREXPOSED_THRESHOLD and metrics["low_clip"] > LOW_CLIP_THRESHOLD:
        defects.append("Underexposed")
        
    # Check for overexposure
    if metrics["mean_luma"] > OVEREXPOSED_THRESHOLD and metrics["high_clip"] > HIGH_CLIP_THRESHOLD:
        defects.append("Overexposed")
        
    # Check for blurriness
    if metrics["laplacian_var"] < SHARPNESS_THRESHOLD:
        defects.append("Blurry")
        
    return defects


def advice_for(defects: List[str]) -> str:
    """
    Generate friendly advice based on detected image defects.
    
    Args:
        defects: List of defect strings from detect_defects()
        
    Returns:
        str: A friendly advice message addressing the detected issues
    """
    advice = []
    
    if "Underexposed" in defects:
        advice.append("Increase exposure or add lighting.")
        
    if "Overexposed" in defects:
        advice.append("Lower exposure; avoid harsh direct light.")
        
    if "Blurry" in defects:
        advice.append("Use a tripod or faster shutter / more light.")
        
    # If no defects were found, provide positive feedback
    if not defects:
        return "Great photo! No obvious technical issues detected."
        
    return " ".join(advice)


# -----------------------------------------------------------------------------
# GRADIO INTERFACE
# -----------------------------------------------------------------------------

def analyze_image(image):
    """
    Main function that processes the uploaded image and returns analysis results.
    
    Args:
        image: PIL image from Gradio interface
        
    Returns:
        tuple: (caption, metrics, defects, advice) for display in the UI
    """
    if image is None:
        return "Please upload an image first.", {}, [], "No image to analyze."
    
    # Step 1: Generate a caption for the image
    caption = generate_caption(image)
    
    # Step 2: Compute image quality metrics
    metrics = compute_metrics(image)
    
    # Step 3: Detect any quality issues
    defects = detect_defects(metrics)
    
    # Step 4: Generate advice based on detected issues
    advice = advice_for(defects)
    
    # Return all results for display
    return caption, metrics, defects, advice


# Set up the Gradio interface
with gr.Blocks(title="Smart Photo Assistant (mini)") as app:
    gr.Markdown("# Smart Photo Assistant (mini)")
    gr.Markdown("Upload a photo to get AI-generated caption and quality analysis")
    
    with gr.Row():
        with gr.Column():
            # Input components
            image_input = gr.Image(type="pil", label="Upload Image")
            analyze_button = gr.Button("Analyze", variant="primary")
        
        with gr.Column():
            # Output components
            caption_output = gr.Markdown(label="Caption")
            metrics_output = gr.JSON(label="Metrics")
            defects_output = gr.JSON(label="Detected Issues")
            advice_output = gr.Markdown(label="Advice")
    
    # Set up the button click event
    analyze_button.click(
        fn=analyze_image,
        inputs=[image_input],
        outputs=[caption_output, metrics_output, defects_output, advice_output]
    )


# Start the Gradio app when the script is run
if __name__ == "__main__":
    app.launch()