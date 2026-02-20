import cv2

class ValueBoxDetector:
    def __init__(self):
        pass

    def detect(self, image):
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

        # Edge detection
        edges = cv2.Canny(gray, 50, 150)

        # Dilate edges
        kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (5, 5))
        edges = cv2.dilate(edges, kernel, iterations=1)

        contours, _ = cv2.findContours(
            edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
        )

        boxes = []

        for cnt in contours:
            approx = cv2.approxPolyDP(cnt, 0.02 * cv2.arcLength(cnt, True), True)

            # Keep rectangles
            if len(approx) == 4:
                x, y, w, h = cv2.boundingRect(approx)

                area = w * h
                aspect_ratio = w / float(h)

                if area < 2000:
                    continue

                if aspect_ratio < 2 or aspect_ratio > 8:
                    continue

                boxes.append((x, y, w, h))

        return boxes
