import cv2
import os


def preprocess_image(input_path, output_path):
    """
    Reads an image, resizes it, removes noise,
    converts it into RGB format and saves it.
    """

    # Read Image
    image = cv2.imread(input_path)

    if image is None:
        print("Image not found")
        return False

    # Resize Image
    image = cv2.resize(image, (224, 224))

    # Remove Noise
    image = cv2.GaussianBlur(image, (3, 3), 0)

    # Convert BGR to RGB
    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    # Save Processed Image
    cv2.imwrite(output_path, cv2.cvtColor(image, cv2.COLOR_RGB2BGR))

    print("Image Preprocessed Successfully")

    return True