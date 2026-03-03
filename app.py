import json
import os
from PIL import Image


def convert_to_json(input_path, output_path):
    print (f"The process has begun: {input_path}")
    try:
        img = Image.open(input_path)

        result = {
            "document": {
                "filename": os.path.basename(input_path),
                "width": img.width,
                "height": img.height,
                "format": img.format,
                "mode": img.mode
            },
            "hierarchy": [
                {
                    "name": "Main_layer",
                    "type": "pixel_layer",
                    "visible": True,
                    "rect": {"x": 0, "y": 0, "w": img.width, "h": img.height}
                }
            ]            
        }

        os.makedirs(os.path.dirname(output_path), exist_ok=True)

        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(result, f, indent=4, ensure_ascii=False)

        print(f"Saccess! JSON saved here: {output_path}")
    
    except Exception as e:
        print(f"Error while converting: {str(e)}")
    
if __name__ == "__main__":
    
    input_folder = "input"
    output_folder = "output"

    all_files = os.listdir(input_folder)

    if all_files:
        target_input = os.path.join(input_folder, all_files[0])
        target_output = os.path.join(output_folder, "data.json")
        convert_to_json(target_input, target_output)
    else:
        print(f" 'input' The folder is empty!")

