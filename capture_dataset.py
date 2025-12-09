import cv2
import os

def create_dataset():
    # Create dataset directory if it doesn't exist
    if not os.path.exists('dataset'):
        os.makedirs('dataset')

    # Load Haar Cascade
    cascade_path = 'haarcascade/haarcascade_frontalface_default.xml'
    face_cascade = cv2.CascadeClassifier(cascade_path)
    
    if face_cascade.empty():
        print(f"Error: Could not load haarcascade from {cascade_path}")
        return

    # Open Webcam
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Error: Could not open webcam.")
        return

    face_id = input('\n Enter user id (e.g., 1) and press <return> ==>  ')
    print("\n [INFO] Initializing face capture. Look at the camera and wait ...")

    count = 0
    max_samples = 50

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Failed to capture image")
            break
            
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5)

        for (x,y,w,h) in faces:
            cv2.rectangle(frame, (x,y), (x+w,y+h), (255,0,0), 2)     
            count += 1
            
            # Save the captured image into the datasets folder
            # Format: User.ID.Count.jpg
            filename = f"dataset/User.{face_id}.{count}.jpg"
            cv2.imwrite(filename, gray[y:y+h,x:x+w])
            
            cv2.imshow('Capture Face', frame)

        # Wait for 50ms
        k = cv2.waitKey(50) & 0xff 
        if k == 27: # Press 'ESC' for exiting video
            break
        elif count >= max_samples: 
             break

    print(f"\n [INFO] Exiting Program. Captured {count} images.")
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    create_dataset()
