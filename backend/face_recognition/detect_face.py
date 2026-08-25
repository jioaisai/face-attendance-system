def detect_faces(image):
	"""Detect faces in a BGR or grayscale OpenCV image."""
	try:
		import cv2
	except ImportError as error:
		raise RuntimeError("OpenCV is required for face detection.") from error

	cascade = cv2.CascadeClassifier(
		cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
	)
	grayscale = image if len(image.shape) == 2 else cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
	return cascade.detectMultiScale(grayscale, scaleFactor=1.2, minNeighbors=5)
