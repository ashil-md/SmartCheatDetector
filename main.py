import cv2
from detector.yolo_detector import YOLODetector
from detector.face_tracker import FaceTracker
from detector.cheat_logic import CheatLogic

def main():
    cap = cv2.VideoCapture(0)

    yolo = YOLODetector("models/best.pt")
    face = FaceTracker()
    logic = CheatLogic()

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        yolo.detect(frame)
        direction = face.get_head_direction(frame)
        alert = logic.check(None, direction)

        cv2.putText(frame, f"HEAD: {direction}", (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

        if alert:
            cv2.putText(frame, "CHEATING ALERT!", (20, 100),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,255), 3)

        cv2.imshow("Smart Cheat Detector", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
