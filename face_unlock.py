import cv2
import numpy as np
import os
import time
import dashboard  # Import the dashboard module

def face_unlock():
    # Check if cv2.face is available
    try:
        recognizer = cv2.face.LBPHFaceRecognizer_create()
    except AttributeError:
        print("[ERROR] cv2.face module not found. Please install opencv-contrib-python.")
        return

    if not os.path.exists('trainer/trainer.yml'):
        print("[ERROR] Model not found. Train the model first using train_model.py")
        return
        
    recognizer.read('trainer/trainer.yml')
    
    cascade_path = r"C:\Users\ASUS\Desktop\Rohit Project\haarcascade\haarcascade_frontalface_default.xml"
    face_cascade = cv2.CascadeClassifier(cascade_path)

    font = cv2.FONT_HERSHEY_SIMPLEX

    # Initialize and start realtime video capture
    cam = cv2.VideoCapture(0)
    cam.set(3, 640) # set video width
    cam.set(4, 480) # set video height

    # Define min window size to be recognized as a face
    minW = 0.1*cam.get(3)
    minH = 0.1*cam.get(4)
    
    # Counter for consecutive successful recognitions
    consecutive_success = 0
    success_threshold = 15  # Number of frames to confirm identity
    
    # Map IDs to Names
    # ID 0 is usually empty, start from 1
    names = ['None', 'You', 'Friend', 'User 3', 'User 4'] 
    
    print("\n [INFO] Starting Face Unlock System. Press 'ESC' to exit.")

    unlocked = False

    prev_time = 0

    while True:
        ret, img = cam.read()
        
        # Calculate FPS
        curr_time = time.time()
        fps = 1 / (curr_time - prev_time) if prev_time > 0 else 0
        prev_time = curr_time

        if not ret:
            print("Failed to capture frame")
            break
            
        gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)

        faces = face_cascade.detectMultiScale( 
            gray,
            scaleFactor = 1.2,
            minNeighbors = 5,
            minSize = (int(minW), int(minH)),
           )

        face_detected = False
        
        for(x,y,w,h) in faces:
            face_detected = True
            id, confidence = recognizer.predict(gray[y:y+h,x:x+w])

            # Check if confidence is less them 100 ==> "0" is perfect match 
            if (confidence < 70):
                status = "Access Granted"
                color = (0, 255, 0) # Green
                
                # Get name from list if ID exists, else default to "User {id}"
                if id < len(names):
                    name = names[id]
                else:
                    name = f"User {id}"
                    
                consecutive_success += 1
            else:
                status = "Access Denied"
                color = (0, 0, 255) # Red
                name = "Unknown"
                consecutive_success = 0 # Reset if unknown face found
            
            cv2.rectangle(img, (x,y), (x+w,y+h), color, 2)
            cv2.putText(img, str(status), (x+5,y-5), font, 1, color, 2)
            cv2.putText(img, str(confidence), (x+5,y+h-5), font, 1, (255,255,0), 1)  
            cv2.putText(img, str(name), (x+5,y-30), font, 1, (255,255,255), 2)

        if not face_detected:
            consecutive_success = 0 # Reset if no face detected

        # Progress bar for unlocking
        if consecutive_success > 0:
            cv2.putText(img, f"Unlocking: {consecutive_success}/{success_threshold}", (10, 30), font, 0.7, (0, 255, 0), 2)

        # Display FPS
        cv2.putText(img, f"FPS: {int(fps)}", (500, 30), font, 0.7, (0, 255, 255), 2)

        cv2.imshow('Face Unlock',img) 

        # Check if unlocked
        if consecutive_success >= success_threshold:
            print("\n [INFO] Access Granted! Launching Dashboard...")
            unlocked = True
            break

        k = cv2.waitKey(1) & 0xff # Press 'ESC' for exiting video
        if k == 27:
            break

    print("\n [INFO] Exiting Program and cleanup stuff")
    cam.release()
    cv2.destroyAllWindows()
    
    if unlocked:
        dashboard.run()

if __name__ == "__main__":
    face_unlock()
