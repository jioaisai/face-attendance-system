import os


def collect_training_images(dataset_dir):
	"""Return image paths available for future model training."""
	image_paths = []
	for root, _, files in os.walk(dataset_dir):
		image_paths.extend(
			os.path.join(root, name)
			for name in files
			if name.lower().endswith((".jpg", ".jpeg", ".png"))
		)
	return sorted(image_paths)


def train_model(dataset_dir):
	"""Validate the dataset and report how many images are ready."""
	images = collect_training_images(dataset_dir)
	return {"success": bool(images), "images": len(images), "message": "Training data collected." if images else "No face images found."}
