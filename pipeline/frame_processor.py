import cv2
from core.value_box_detector import ValueBoxDetector

FIELDS = [
    "MATERIAL'S",
    "MATEL MATERIAL'S",
    "Total Machine Counter"
]

def crop_dashboard(image):
    h, w, _ = image.shape
    image = image[int(h*0.08):, :]
    image = image[:int(image.shape[0]*0.95), :]
    return image

def enhance_roi(roi):
    roi = cv2.resize(roi, None, fx=3, fy=3, interpolation=cv2.INTER_CUBIC)
    gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
    clahe = cv2.createCLAHE(2.0, (8,8))
    enhanced = clahe.apply(gray)
    return cv2.cvtColor(enhanced, cv2.COLOR_GRAY2BGR)

class FrameProcessor:
    def __init__(self, ocr_engine, correction_engine, schema_validator):
        self.ocr = ocr_engine
        self.correction = correction_engine
        self.schema = schema_validator
        self.box_detector = ValueBoxDetector()

    def process(self, image):
        image = crop_dashboard(image)

        boxes = self.box_detector.detect(image)

        # Sort boxes vertically
        boxes = sorted(boxes, key=lambda b: b[1])

        output = {}

        for i, box in enumerate(boxes):

            if i >= len(FIELDS):
                break

            x, y, w, h = box

            roi = image[y:y+h, x:x+w]
            roi = enhance_roi(roi)

            value_text = self.ocr.read_roi(roi)

            field_name = FIELDS[i]

            field_config = self.schema.get_config(field_name)

            if field_config:
                value_text = self.correction.correct_number(value_text)
                valid = self.schema.validate_number(value_text, field_config)
            else:
                valid = True

            output[field_name] = {
                "value": value_text,
                "valid": valid
            }

        return output
