import cv2

def draw_box(frame, box, label):
    x1, y1, x2, y2 = map(int, box)
    cv2.rectangle(frame, (x1,y1), (x2,y2), (255,0,0), 2)
    cv2.putText(frame, label, (x1,y1-10),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255,0,0), 2)
