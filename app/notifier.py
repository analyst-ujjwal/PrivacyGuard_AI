def evaluate_faces(face_count: int):
    if face_count == 2:
        return "⚠ Someone is looking at your screen"
    elif face_count > 2:
        return "🚨 Multiple users trying to look at your screen"
    return None
