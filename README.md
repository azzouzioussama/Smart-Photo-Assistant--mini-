# Smart Photo Assistant (mini)

A simple Python web application that analyzes photos using computer vision and AI to provide helpful feedback on image quality and generate image captions.

## Features

- **AI Image Captioning**: Automatically generates descriptive captions for your photos using the Salesforce BLIP model
- **Image Quality Analysis**: Provides metrics on brightness, exposure levels, and sharpness
- **Quality Issue Detection**: Identifies common problems like underexposure, overexposure, and blurriness
- **Photography Tips**: Offers simple advice based on detected issues to help improve your photos
- **User-Friendly Interface**: Easy-to-use web interface built with Gradio

## Screenshot

*Upload a screenshot of your application here once it's running*

## Installation

1. Clone this repository:
```bash
git clone https://github.com/azzouzioussama/Smart-Photo-Assistant--mini-
cd SPA-mini
```

2. Create and activate a virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Hugging Face Authentication

This application uses the Salesforce BLIP model from Hugging Face, which requires authentication. You'll need to:

1. Create a free account at [Hugging Face](https://huggingface.co/join)
2. Generate an access token at [Hugging Face Settings](https://huggingface.co/settings/tokens)
3. Set up your token using one of these methods:

### Option 1: Using a .env file (recommended)

1. Copy the example .env file:
```bash
cp .env.example .env
```

2. Edit the .env file and replace `your_huggingface_token_here` with your actual token.

### Option 2: Using environment variables directly

Set the token as an environment variable before running the app:

```bash
# On Linux/Mac
export HF_TOKEN=your_huggingface_token_here

# On Windows PowerShell
$env:HF_TOKEN="your_huggingface_token_here"

# On Windows Command Prompt
set HF_TOKEN=your_huggingface_token_here
```

## Usage

1. Start the application (after setting your Hugging Face token):
```bash
python app.py
```

2. Open your web browser and go to the URL displayed in the terminal (typically http://127.0.0.1:7860)

3. Upload an image using the interface

4. Click the "Analyze" button to process the image

5. Review the caption, metrics, and any advice provided

## Technical Details

- **Image Captioning**: Uses the Salesforce/blip-image-captioning-base model via Hugging Face Transformers
- **Image Analysis**: Employs OpenCV and NumPy for computing image metrics:
  - Brightness: Mean luminance across the image
  - Exposure: Percentage of pixels clipped in shadows or highlights
  - Sharpness: Variance of Laplacian (lower values indicate blurrier images)
- **Web Interface**: Built with Gradio 4.0+

## Customization

You can easily adjust the analysis thresholds by modifying the constants at the top of `app.py`:

- `UNDEREXPOSED_THRESHOLD`: Mean luminance threshold for underexposure detection
- `OVEREXPOSED_THRESHOLD`: Mean luminance threshold for overexposure detection
- `LOW_CLIP_THRESHOLD`: Shadow clipping percentage threshold
- `HIGH_CLIP_THRESHOLD`: Highlight clipping percentage threshold
- `SHARPNESS_THRESHOLD`: Laplacian variance threshold for blur detection

## Dependencies

- gradio>=4.0.0
- pillow
- numpy
- opencv-python-headless
- transformers
- torch

## License

[Choose an appropriate license for your project]

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Acknowledgements

- This project uses the [BLIP Image Captioning model](https://huggingface.co/Salesforce/blip-image-captioning-base) by Salesforce
- UI built with [Gradio](https://www.gradio.app/)