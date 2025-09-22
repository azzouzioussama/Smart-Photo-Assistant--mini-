# Smart Photo Assistant (mini) - AI Coding Assistant Guide

This document provides essential context for AI coding assistants to work effectively with this project.

⚠️ **Important**: The application requires a Hugging Face token to authenticate and download the BLIP model. Without this token, the app will fail with a 401 Unauthorized error.

## Project Overview

Smart Photo Assistant (mini) is a Python web application that analyzes images using computer vision and AI techniques. The app provides image captioning and quality analysis in a simple, user-friendly interface.

### Core Functionality

- **AI Image Captioning**: Uses Salesforce/blip-image-captioning-base model via Hugging Face Transformers
- **Image Quality Analysis**: Computes brightness, exposure, and sharpness metrics
- **Quality Issue Detection**: Identifies underexposure, overexposure, and blurriness
- **Photography Tips**: Offers advice based on detected issues

## Architecture & Structure

The application follows a simple single-file structure:

- `app.py`: Contains all application logic in a well-organized sequence:
  - Constants (thresholds for quality analysis)
  - Core functions (captioning, metrics, defect detection, advice)
  - Gradio UI setup

## Key Components & Data Flow

1. **Image Input** → Uploaded via Gradio interface
2. **Image Processing Pipeline**:
   ```
   upload → generate_caption() → compute_metrics() → detect_defects() → advice_for()
   ```
3. **Output**: Caption, metrics, detected issues, and practical advice

## Development Workflows

### Setup & Run

```bash
# Create and activate virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set Hugging Face token (required for authentication)
# Method 1: Using .env file (recommended)
cp .env.example .env
# Edit .env and add your token

# Method 2: Using environment variables
export HF_TOKEN=your_huggingface_token_here  # Required for BLIP model access

# Run the application
python app.py
```

The app will be available at http://127.0.0.1:7860 by default.

### Configuration

All image quality analysis thresholds are defined as constants at the top of `app.py`:

```python
# Example threshold customization
UNDEREXPOSED_THRESHOLD = 90     # Mean luminance below this value may indicate underexposure
OVEREXPOSED_THRESHOLD = 165     # Mean luminance above this value may indicate overexposure
```

Adjust these values to change the sensitivity of quality issue detection.

## Code Patterns & Conventions

- **Type Hints**: Functions use type hints (Dict, List, etc.) for clarity
- **Function Structure**: Functions follow a clear input → process → return pattern
- **Error Handling**: Try/except blocks are used for external service calls (e.g., AI model)
- **Comments**: Docstrings and comments explain complex parts of the code

## Dependencies

The application relies on:
- `gradio`: Web interface
- `transformers` & `torch`: AI image captioning
- `opencv-python-headless`, `numpy`, `pillow`: Image analysis

## Extension Points

When adding new features, consider:

1. Adding new metrics to `compute_metrics()` function
2. Extending the defect detection in `detect_defects()` function
3. Adding corresponding advice in `advice_for()` function
4. Updating the Gradio UI components as needed

## Testing

Currently, the project doesn't have formal tests. When implementing tests, focus on:
- Image processing functions with various test images
- Threshold-based detection logic
- Error handling for edge cases (corrupted images, etc.)