import cv2
from camera import open_camera
from detector import FaceDetector
from notifier import evaluate_faces
from config import SHOW_CAMERA, CAMERA_INDEX, FACE_MODEL_PATH


def run():
    cap = open_camera(CAMERA_INDEX)
    detector = FaceDetector(FACE_MODEL_PATH)

    last_state = None  # track terminal output state

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        faces = detector.detect(frame)
        face_count = len(faces)
        message = evaluate_faces(face_count)

        # =========================
        # TERMINAL STATUS LOGIC
        # =========================
        if face_count <= 1:
            state = ""
        elif face_count == 2:
            state = "WARNING: Someone is looking at your screen"
        else:
            state = "CRITICAL: Multiple users trying to look at your screen"

        # Print only if state changes
        if state != last_state:
            print(state)
            last_state = state

        # =========================
        # DEV MODE VISUALS
        # =========================
        if SHOW_CAMERA:
            for (x, y, w, h) in faces:
                cv2.rectangle(
                    frame,
                    (x, y),
                    (x + w, y + h),
                    (0, 255, 0),
                    2
                )

            if message:
                cv2.putText(
                    frame,
                    message,
                    (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.9,
                    (0, 0, 255),
                    2,
                    cv2.LINE_AA
                )

            cv2.imshow("PrivacyGuard AI (DEV)", frame)

            if cv2.waitKey(1) & 0xFF == 27:
                break
        else:
            # =========================
            # PRODUCTION MODE
            # =========================
            if message:
                print(message)

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    run()
