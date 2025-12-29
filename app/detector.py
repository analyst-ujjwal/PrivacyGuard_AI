import cv2

class FaceDetector:
    def __init__(self, model_path: str):
        self.cascade = cv2.CascadeClassifier(model_path)
        if self.cascade.empty():
            raise RuntimeError("Failed to load face detection model")

    def detect(self, frame):
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = self.cascade.detectMultiScale(
            gray,
            scaleFactor=1.2,
            minNeighbors=5,
            minSize=(60, 60)
        )
        return faces
