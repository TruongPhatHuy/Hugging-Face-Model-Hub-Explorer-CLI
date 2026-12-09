import requests
import sys
import json

def main():
    models = fetch_models()
    framework_stats = analyze_frameworks(models=models)
    display_report(models=models, framework_stats=framework_stats)
    save_report(models=models)

def fetch_models():
    if len(sys.argv) != 2:
        sys.exit("again!\n syntax: python hf_explorer.py <keyword>")

    url = "https://huggingface.co/api/models"
    headers = {"User-Agent": "Mozilla/5.0"}
    params = {"search" : sys.argv[1], "limit" : 20, "sort" : "downloads", "direction" : "-1"}

    try:
        response = requests.get(url, params=params, headers=headers, timeout= 5)
    except requests.RequestException as e:
        sys.exit(f"timeout: {e}")

    if response.status_code != 200:
        sys.exit(f"error: {response.status_code}")

    models = response.json()

    if len(models) == 0:
        sys.exit(f"unknown: {models}")

    return models

def analyze_frameworks(models):
    framework_stats = {"pytorch":0, "tensorflow":0, "onnx":0, "safetensors":0, "gguf":0}
    for model in models:
        model_tags = {tag.lower() for tag in (model.get("tags") or [])}
        for frame in framework_stats:
            if frame in model_tags:
                framework_stats[frame] += 1
    return framework_stats

def save_report(models, filename="hf_report.json"):
    report = []
    for m in models[:5]:
        report.append({"id": m.get('id'), "downloads": m.get('downloads') or 0, "likes": m.get('likes') or 0, "pipeline_tag": m.get('pipeline_tag') or 'unknown', "tags": m.get('tags') or 'unknown'})
    try:
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(report, f, indent=2, ensure_ascii=False)
            print("Saved file successfully!")
    except OSError as e:
        sys.exit(f"OSError: {e}")

def display_report(models, framework_stats):
    for m in models[:5]:
        print("-"*50)
        print(f"Model ID: {m.get('id')}")
        print(f"Downloads: {m.get('downloads') or 0 :,}")
        print(f"Likes: {m.get('likes') or 0 :,}")
        print(f"Pipeline tag: {m.get('pipeline_tag') or 'unknown'}")
        print(f"Tags: {m.get('tags') or 'unknown'}")
        print("-"*50)

    print("-"*50)
    print("Framework Distribution (Top 20 models):")
    for i, (frame, count) in enumerate(sorted(framework_stats.items(), key= lambda item: item[1], reverse = True), start=1):
        print(f"{i}. {frame}: {count}")
    print("-"*50)

if __name__ == "__main__":
    main()