import os

SHOW_CAMERA = os.getenv("SHOW_CAMERA", "true").lower() == "false"
CAMERA_INDEX = int(os.getenv("CAMERA_INDEX", 1))
FACE_MODEL_PATH = os.getenv(
    "FACE_MODEL_PATH",
    "models/haarcascade_frontalface_default.xml"
)
