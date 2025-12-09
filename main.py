import os
import sys

def main():
    while True:
        print("\n=== Face Unlock System Manager ===")
        print("1. Capture New User Face")
        print("2. Train Model")
        print("3. Run Face Unlock System")
        print("4. Exit")
        
        choice = input("Select an option (1-4): ")
        
        if choice == '1':
            import capture_dataset
            capture_dataset.create_dataset()
        elif choice == '2':
            import train_model
            train_model.train_face_recognizer()
        elif choice == '3':
            import face_unlock
            face_unlock.face_unlock()
        elif choice == '4':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
