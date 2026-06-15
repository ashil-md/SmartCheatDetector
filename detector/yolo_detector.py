from ultralytics import YOLO

class YOLODetector:
    def __init__(self, model_path):
        try:
            self.model = YOLO(model_path)
        except:
            self.model = YOLO("yolov8n.pt")

    def detect(self, frame):
        results = self.model(frame, verbose=False)
        return results[0]
