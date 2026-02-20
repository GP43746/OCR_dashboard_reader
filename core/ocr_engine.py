import easyocr

class OCREngine:
    def __init__(self):
        self.reader = easyocr.Reader(['en'], gpu=False)

    def read_full_image(self, image):
        image_rgb = image[:, :, ::-1]
        results = self.reader.readtext(image_rgb)

        detections = []

        for (bbox, text, confidence) in results:
            x_coords = [p[0] for p in bbox]
            y_coords = [p[1] for p in bbox]

            detections.append({
                "text": text.strip(),
                "confidence": float(confidence),
                "x_min": min(x_coords),
                "x_max": max(x_coords),
                "y_min": min(y_coords),
                "y_max": max(y_coords),
                "center_y": sum(y_coords) / len(y_coords)
            })

        return detections

    def read_roi(self, image):
        image_rgb = image[:, :, ::-1]
        results = self.reader.readtext(image_rgb)

        if not results:
            return ""

        return results[0][1].strip()
