def recognize_face(image, model=None):
	"""Recognize a face using a supplied model; return None when unknown."""
	if model is None:
		return None
	prediction = model.predict(image)
	return prediction[0] if prediction else None
