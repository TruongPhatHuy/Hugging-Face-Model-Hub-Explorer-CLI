import json
from hf_explorer import analyze_frameworks, save_report

# test analyze_frameworks
def test_analyze_basic_and_case_insensitive():
    models = [
        {
            "id": "yolov8-tph",
            "downloads": 100000,
            "likes": 100,
            "pipeline_tag": "unknown",
            "tags": [
                "PyTorch",
                "ONNX",
                "gguf"
            ]
        },
        {
            "id": "yolov8-tph-huggingface",
            "downloads": 999,
            "likes": 1234,
            "pipeline_tag": "unknown",
            "tags": [
                "pytorch",
                "onnx",
                "gguf"
            ]
        },
    ]
    framework_stats = analyze_frameworks(models=models)
    assert framework_stats == {"pytorch": 2, "tensorflow": 0, "onnx": 2, "safetensors": 0, "gguf": 2}

def test_analyze_duplicate_tags_in_one_model():
    models = [
        {
            "id": "yolov8-tph",
            "downloads": 100000,
            "likes": 100,
            "pipeline_tag": "unknown",
            "tags": [
                "PyTorch",
                "pytorch",
                "PYTORCH"
            ]
        },

    ]
    framework_stats = analyze_frameworks(models=models)
    assert framework_stats == {"pytorch":1, "tensorflow":0, "onnx":0, "safetensors":0, "gguf":0}

def test_analyze_missing_or_empty_tags():
    models = [
        {
            "id": "yolov8-tph-empty",
            "downloads": 100000,
            "likes": 100,
            "pipeline_tag": "unknown",
            "tags": []
        },
        {
            "id": "yolov8-tph-none",
            "downloads": 100000,
            "likes": 100,
            "pipeline_tag": "unknown",
            "tags": None
        },
        {
            "id": "yolov8-tph-no-tags",
            "downloads": 100000,
            "likes": 100,
            "pipeline_tag": "unknown",
        }
    ]
    framework_stats = analyze_frameworks(models=models)
    assert framework_stats == {"pytorch":0, "tensorflow":0, "onnx":0, "safetensors":0, "gguf":0}

def test_analyze_empty_list():
    models = []
    framework_stats = analyze_frameworks(models=models)
    assert framework_stats == {"pytorch":0, "tensorflow":0, "onnx":0, "safetensors":0, "gguf":0}

# test save_report
def test_save_report_limits_and_normalizes(tmp_path):
    output_file = tmp_path / "test_report.json"
    dummy_models = [
        {
            "id": "yolov8-tph-1",
            "downloads": 100000,
            "likes": 100,
            "pipeline_tag": "unknown",
            "tags": [
                "PyTorch",
                "ONNX",
                "gguf"
            ]
        },
        {
            "id": "yolov8-tph-2",
            "downloads": 999,
            "likes": 1234,
            "pipeline_tag": "unknown",
            "tags": [
                "pytorch",
                "onnx",
                "gguf"
            ]
        },
        {
            "id": "yolov8-tph-3-empty-something",
            "downloads": None,
            "likes": None,
            "tags": [
                "PyTorch",
                "ONNX",
                "gguf"
            ]
        },
        {
            "id": "yolov8-tph-4",
            "downloads": 100000,
            "likes": 100,
            "pipeline_tag": "unknown",
            "tags": [
                "PyTorch",
                "ONNX",
                "gguf"
            ]
        },
        {
            "id": "yolov8-tph-5",
            "downloads": 100000,
            "likes": 100,
            "pipeline_tag": "unknown",
            "tags": [
                "PyTorch",
                "ONNX",
                "gguf"
            ]
        },
        {
            "id": "yolov8-tph-6",
            "downloads": 100000,
            "likes": 100,
            "pipeline_tag": "unknown",
            "tags": [
                "PyTorch",
                "ONNX",
                "gguf"
            ]
        },
    ]
    save_report(models=dummy_models, filename=output_file)
    assert output_file.exists()
    with open(output_file, "r", encoding="utf-8") as f:
        report_dummy_models = json.load(f)

    assert len(report_dummy_models) == 5
    assert report_dummy_models[2].get("downloads") == 0
    assert report_dummy_models[2].get("likes") == 0
    assert report_dummy_models[2].get("pipeline_tag") == "unknown"

    