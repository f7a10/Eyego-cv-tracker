import cv2 


v= cv2.VideoCapture("test_video.mp4")

if not v.isOpened():
    print('error video not found')
    exit()

ret , frame= v.read()
if not ret:
    exit()

box=cv2.selectROI('Tracer', frame, False)


#--
tracker= cv2.TrackerCSRT_create()
tracker.init(frame , box)

while True:
    timer = cv2.getTickCount()
    ret,frame= v.read()
    if not ret:
        break

    #--    
    success, box = tracker.update(frame)
    h_frame, w_frame = frame.shape[:2]

    if success:
        x,y , w, h= [int(v) for v in box]


        #--
        margin = 3 
        if x <= margin or y <= margin or (x + w) >= (w_frame - margin) or (y + h) >= (h_frame - margin):
            cv2.putText(frame, "Lost (Out of Bounds)", (20, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
        else:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            cv2.putText(frame, "Tracking", (20, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
    else:
        cv2.putText(frame, "Lost", (20, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

    fps = cv2.getTickFrequency() / (cv2.getTickCount() - timer)
    cv2.putText(frame, f"FPS: {int(fps)}", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 0), 2)

    cv2.imshow("Tracker", frame)

    #--
    key = cv2.waitKey(30) & 0xFF
    if key== ord('q'):
        break
    elif key== ord('r'):
        bbox= cv2.selectROI("Tracker", frame, False)
        tracker =  cv2.TrackerCSRT_create()
        tracker.init(frame, bbox)


v.release()
cv2.destroyAllWindows()