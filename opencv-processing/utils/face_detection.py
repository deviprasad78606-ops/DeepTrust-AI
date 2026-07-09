import cv2

def detect_face(image_path, output_path):

    image = cv2.imread(image_path)

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades +
        'haarcascade_frontalface_default.xml'
    )

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5
    )

    if len(faces) == 0:
        print("No Face Found")
        return False

    x, y, w, h = faces[0]

    face = image[y:y+h, x:x+w]

    cv2.imwrite(output_path, face)

    print("Face Saved")

    return True