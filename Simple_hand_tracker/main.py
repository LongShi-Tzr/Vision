import os
import time
import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision



base_options = python.BaseOptions(model_asset_path = 'hand_landmarker.task')
options = vision.HandLandmarkerOptions(
    base_options=base_options , 
    num_hands=2 ,
    min_hand_detection_confidence=0.5 ,
    min_tracking_confidence =0.5 ,
    running_mode= vision.RunningMode.VIDEO
)

with vision.HandLandmarker.create_from_options(options) as landmarker:
    cap = cv2.VideoCapture(0)
    # directory to save screenshots (manual only)
    screenshot_dir = os.path.join('docs', 'screenshots')
    os.makedirs(screenshot_dir, exist_ok=True)
    
    while cap.isOpened():
        success, frame = cap.read()
        if not success: 
            break
        
        frame = cv2.flip(frame, 1)
        # Parameters: image, text, position(x,y), font, scale, color(BGR), thickness
        cv2.putText(frame, "Press 'Q' to Quit", (10, 30), 
            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 100, 0), 2)
        cv2.putText(frame, "Press 'S' to take Screenshot", (10, 60), 
            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 100, 0), 2)
        
        
        
        
        
        
        rgb_frame = cv2.cvtColor(frame , cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)
        timestamp = int(cap.get(cv2.CAP_PROP_POS_MSEC))
        
        
        
        result = landmarker.detect_for_video(mp_image, timestamp)
        
        
        if result.hand_landmarks:
            for landmarks in result.hand_landmarks:
                for landmark in landmarks:
                    x= int(landmark.x * frame.shape[1])
                    y= int(landmark.y * frame.shape[0])
                    cv2.circle ( frame, (x,y) , 5, (0, 255,0), -1)


        cv2.imshow('MediaPipe Hand Tracking', frame)
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break
        elif key == ord('s'):
            now = time.time()
            fname = os.path.join(screenshot_dir, f"screenshot_{int(now)}.png")
            cv2.imwrite(fname, frame)
            print(f"Saved screenshot: {fname}")
            cv2.putText(frame, 'Screenshot saved', (10,80), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,255,0), 2)
            cv2.imshow('MediaPipe Hand Tracking', frame)
        
        
cap.release()
cv2.destroyAllWindows()