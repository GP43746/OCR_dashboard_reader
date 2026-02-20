import cv2
from core.ocr_engine import OCREngine
from core.correction_engine import CorrectionEngine
from core.schema_validator import SchemaValidator
from pipeline.frame_processor import FrameProcessor

image = cv2.imread("E:\OneDrive\Desktop\Screenshot 2026-02-17 014705.png")

if image is None:
    raise ValueError("Image not loaded.")

ocr = OCREngine()
correction = CorrectionEngine("config/correction_rules.yaml")
schema = SchemaValidator("config/schema.yaml")

processor = FrameProcessor(ocr, correction, schema)

result = processor.process(image)

def print_pretty(result):
    print("\n" + "="*50)
    print(" DASHBOARD EXTRACTION RESULT ")
    print("="*50)

    for field, data in result.items():
        value = data["value"]
        status = "✔ VALID" if data["valid"] else "✖ INVALID"

        print(f"{field:<30} | {value:<15} ")

    print("="*50 + "\n")


print_pretty(result)

