import cv2
import numpy as np
import os

def train_face_recognizer():
    path = 'dataset'
    
    # Check if cv2.face is available
    try:
        recognizer = cv2.face.LBPHFaceRecognizer_create()
    except AttributeError:
        print("[ERROR] cv2.face module not found. Please install opencv-contrib-python.")
        print("Run: pip install opencv-contrib-python")
        return

    def getImagesAndLabels(path):
        imagePaths = [os.path.join(path,f) for f in os.listdir(path) if f.endswith('.jpg')]     
        faceSamples=[]
        ids = []

        for imagePath in imagePaths:
            # Read image in grayscale
            img_numpy = cv2.imread(imagePath, cv2.IMREAD_GRAYSCALE)
            
            if img_numpy is None:
                continue

            # Get the label from the filename
            # Filename format: User.ID.Count.jpg
            filename = os.path.split(imagePath)[-1]
            try:
                id = int(filename.split(".")[1])
            except (IndexError, ValueError):
                print(f"Skipping file {filename}: invalid format")
                continue
            
            faceSamples.append(img_numpy)
            ids.append(id)

        return faceSamples,ids

    print ("\n [INFO] Training faces. It will take a few seconds. Wait ...")
    
    if not os.path.exists(path) or not os.listdir(path):
        print("[ERROR] Dataset directory is empty or does not exist. Run capture_dataset.py first.")
        return

    faces,ids = getImagesAndLabels(path)
    
    if len(faces) == 0:
        print("[ERROR] No faces found in dataset.")
        return

    recognizer.train(faces, np.array(ids))

    # Save the model into trainer/trainer.yml
    if not os.path.exists('trainer'):
        os.makedirs('trainer')
        
    recognizer.write('trainer/trainer.yml') 

    print("\n [INFO] {0} faces trained. Exiting Program".format(len(np.unique(ids))))

if __name__ == "__main__":
    train_face_recognizer()
