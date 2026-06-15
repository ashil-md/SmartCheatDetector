import cv2
import mediapipe as mp

class FaceTracker:
    def __init__(self):
        self.face_mesh = mp.solutions.face_mesh.FaceMesh(refine_landmarks=True)

    def get_head_direction(self, frame):
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        result = self.face_mesh.process(rgb)

        if not result.multi_face_landmarks:
            return "NO FACE"

        nose_x = result.multi_face_landmarks[0].landmark[1].x

        if nose_x < 0.45:
            return "LEFT"
        elif nose_x > 0.55:
            return "RIGHT"
        return "FRONT"
