import cv2
from deepface import DeepFace

# Initialize the video capture
cap = cv2.VideoCapture(0)  # 0 for webcam, or provide video file path

while True:

    
    # Capture frame-by-frame
    ret, frame = cap.read()

    if not ret:
        break

    # Detect facial features using DeepFace
    try:
        # Analyzing the image (gender, age, emotion, race)
        analysis = DeepFace.analyze(frame, actions=['gender', 'age', 'emotion', 'race'], enforce_detection=False)

        # Extract relevant information
        gender = analysis[0]['gender']
        age = analysis[0]['age']
        emotion = analysis[0]['dominant_emotion']
        race = analysis[0]['dominant_race']

        # Add the analysis results as text on the frame
        font = cv2.FONT_HERSHEY_SIMPLEX
        cv2.putText(frame, f"Gender: {gender}", (20, 30), font, 1, (255, 0, 0), 2, cv2.LINE_AA)
        cv2.putText(frame, f"Age: {age}", (20, 60), font, 1, (255, 0, 0), 2, cv2.LINE_AA)
        cv2.putText(frame, f"Emotion: {emotion}", (20, 90), font, 1, (255, 0, 0), 2, cv2.LINE_AA)
        cv2.putText(frame, f"Race: {race}", (20, 120), font, 1, (255, 0, 0), 2, cv2.LINE_AA)

    except Exception as e:
        print(f"Error: {e}")

    # Display the resulting frame
    cv2.imshow('Video', frame)

    # Exit the loop if 'q' is pressed
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release the capture object and close all OpenCV windows
cap.release()
cv2.destroyAllWindows()