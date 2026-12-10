# HF Model Explorer

A lightweight Python command-line interface (CLI) tool to query, analyze framework adoption across top models, and export structured JSON reports from the Hugging Face Hub API.

## Features

* **Real-Time Hub Querying:** Searches models on Hugging Face Hub by keyword and sorts results by download count in descending order (top 20 models).
* **Framework Ecosystem Analysis:** Aggregates tag distributions across 5 major AI frameworks and model formats (`pytorch`, `tensorflow`, `onnx`, `safetensors`, `gguf`) in $O(N + K)$ time.
* **Structured JSON Export:** Normalizes missing metadata fields and exports a clean summary of the top 5 models to `hf_report.json`.

## Prerequisites

* Python 3.10 or higher
* `requests` library

## Installation

1. Clone the repository and navigate to the project directory:
   ```bash
   git clone https://github.com/TruongPhatHuy/Hugging-Face-Model-Hub-Explorer-CLI.git
   cd hf-model-explorer
   ```

2. Create a virtual environment and install dependencies:
   ```bash
   python -m venv .venv
   # Windows PowerShell:
   .\.venv\Scripts\Activate.ps1
   # macOS / Linux:
   # source .venv/bin/activate

   pip install -r requirements.txt
   ```

## Usage

Run the script from the terminal with your target search keyword:

```bash
python hf_explorer.py yolo
```

### Example Output

```text
--------------------------------------------------
Model ID: Bingsu/yolo-world-mirror
Downloads: 1,099,064
Likes: 6
Pipeline tag: unknown
Tags: ['ultralytics', 'license:agpl-3.0', 'region:us']
--------------------------------------------------
...
--------------------------------------------------
Framework Distribution (Top 20 models):
1. pytorch: 12
2. safetensors: 8
3. onnx: 4
4. tensorflow: 1
5. gguf: 0
--------------------------------------------------
Saved file successfully!
```

After execution, check `hf_report.json` in the root directory for the exported top 5 model metadata.

## Project Structure

```text
├── hf_explorer.py      # Main CLI entrypoint and API/analysis logic
├── requirements.txt    # Python dependencies
├── .gitignore          # Excludes virtual environment, cache, and generated reports
└── README.md           # Project documentation
```