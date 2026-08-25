import { useEffect, useRef, useState } from "react";
import { detectFace, scanAttendance } from "../services/api";

function TakeAttendance() {
	const [message, setMessage] = useState("Loading AI face scanner...");
	const [scanning, setScanning] = useState(false);
	const [cameraOpen, setCameraOpen] = useState(false);
	const [visualState, setVisualState] = useState("idle");
	const [student, setStudent] = useState(null);
	const [matchPercent, setMatchPercent] = useState(0);
	const videoRef = useRef(null);
	const canvasRef = useRef(null);
	const captureCanvasRef = useRef(null);
	const streamRef = useRef(null);
	const landmarkerRef = useRef(null);
	const animationRef = useRef(null);
	const visualStateRef = useRef("idle");
	const studentRef = useRef(null);
	const matchPercentRef = useRef(0);

	function setScannerState(nextState) {
		visualStateRef.current = nextState;
		setVisualState(nextState);
	}

	function drawHud(context, width, height) {
		const currentStudent = studentRef.current;
		context.font = "600 14px Arial";
		context.fillStyle = visualStateRef.current === "matched" ? "#86efac" : "#fca5a5";
		context.fillText(visualStateRef.current === "matched" ? "FACE MATCHED" : "AI FACE SCANNING", 20, 30);
		context.font = "12px Arial";
		context.fillStyle = "#ffffff";
		context.fillText(`NAME: ${currentStudent?.name || "SEARCHING"}`, 20, height - 56);
		context.fillText(`ROLL NO: ${currentStudent?.roll_number || "--"}`, 20, height - 38);
		context.fillText(`MATCH: ${matchPercentRef.current}%`, 20, height - 20);
		context.textAlign = "right";
		context.fillText(`STATUS: ${currentStudent ? "PRESENT" : "AWAITING MATCH"}`, width - 20, height - 20);
		context.textAlign = "left";
	}

	function drawLandmarks(result) {
		const canvas = canvasRef.current;
		if (!canvas) return;
		canvas.width = videoRef.current?.videoWidth || canvas.width;
		canvas.height = videoRef.current?.videoHeight || canvas.height;
		const context = canvas.getContext("2d");
		context.clearRect(0, 0, canvas.width, canvas.height);
		if (!result?.multiFaceLandmarks?.length) return;
		const landmarks = result.multiFaceLandmarks[0];
		const color = visualStateRef.current === "matched" ? "#22c55e" : "#ef4444";
		context.strokeStyle = color;
		context.fillStyle = color;
		context.shadowColor = color;
		context.shadowBlur = 8;
		context.lineWidth = 1.2;
		const connections = window.FACEMESH_TESSELATION || [];
		connections.forEach(([start, end]) => {
			const first = landmarks[start];
			const second = landmarks[end];
			if (!first || !second) return;
			context.beginPath();
			context.moveTo(first.x * canvas.width, first.y * canvas.height);
			context.lineTo(second.x * canvas.width, second.y * canvas.height);
			context.stroke();
		});
		landmarks.forEach((landmark, index) => {
			if (index % 2 !== 0) return;
			context.beginPath();
			context.arc(landmark.x * canvas.width, landmark.y * canvas.height, 1.8, 0, Math.PI * 2);
			context.fill();
		});
		context.shadowBlur = 0;
		drawHud(context, canvas.width, canvas.height);
	}

	useEffect(() => {
		let active = true;
		async function startCamera() {
			try {
				if (!window.FaceMesh) throw new Error("MediaPipe is unavailable");
				const landmarker = new window.FaceMesh({
					locateFile: (file) => `https://cdn.jsdelivr.net/npm/@mediapipe/face_mesh/${file}`
				});
				landmarker.setOptions({ maxNumFaces: 1, refineLandmarks: true, minDetectionConfidence: 0.5, minTrackingConfidence: 0.5 });
				landmarker.onResults(drawLandmarks);
				const stream = await navigator.mediaDevices.getUserMedia({ video: { facingMode: "user" } });
				if (!active) return stream.getTracks().forEach((track) => track.stop());
				landmarkerRef.current = landmarker;
				streamRef.current = stream;
				videoRef.current.srcObject = stream;
				setCameraOpen(true);
				setMessage("Camera ready. Center your face in the mesh.");
			} catch {
				setMessage("AI scanner or camera could not start. Check camera permission and internet access.");
			}
		}
		startCamera();
		return () => {
			active = false;
			cancelAnimationFrame(animationRef.current);
			streamRef.current?.getTracks().forEach((track) => track.stop());
			landmarkerRef.current?.close();
		};
	}, []);

	useEffect(() => {
		if (!cameraOpen || !landmarkerRef.current) return undefined;
		const trackFace = async () => {
			if (videoRef.current?.readyState >= 2) {
				await landmarkerRef.current.send({ image: videoRef.current });
			}
			animationRef.current = requestAnimationFrame(trackFace);
		};
		animationRef.current = requestAnimationFrame(trackFace);
		return () => cancelAnimationFrame(animationRef.current);
	}, [cameraOpen]);

	function closeCamera() {
		streamRef.current?.getTracks().forEach((track) => track.stop());
		streamRef.current = null;
		if (videoRef.current) videoRef.current.srcObject = null;
		setCameraOpen(false);
		setScannerState("idle");
		setMessage("Camera closed.");
	}

	async function openCamera() {
		try {
			const stream = await navigator.mediaDevices.getUserMedia({ video: { facingMode: "user" } });
			streamRef.current = stream;
			videoRef.current.srcObject = stream;
			setCameraOpen(true);
			setMessage("Camera is ready.");
		} catch {
			setMessage("Camera access was denied or is unavailable.");
		}
	}

	async function submit(event) {
		event.preventDefault();
		if (!streamRef.current) return setMessage("Open the camera before scanning.");
		setScanning(true);
		setScannerState("scanning");
		setStudent(null);
		studentRef.current = null;
		setMatchPercent(0);
		matchPercentRef.current = 0;
		setMessage("Scanning face against the student database...");
		try {
			const canvas = captureCanvasRef.current;
			canvas.width = videoRef.current.videoWidth;
			canvas.height = videoRef.current.videoHeight;
			canvas.getContext("2d").drawImage(videoRef.current, 0, 0);
			const image = canvas.toDataURL("image/jpeg", 0.85);
			const detection = await detectFace(image);
			if (!detection.detected) throw new Error("No face detected. Center your face and try again.");
			const result = await scanAttendance(image);
			setScannerState("matched");
			setStudent(result.student);
			studentRef.current = result.student;
			setMatchPercent(result.match_percent || 0);
			matchPercentRef.current = result.match_percent || 0;
			setMessage(result.message);
		} catch (error) {
			setScannerState(error.data?.matched ? "matched" : "scanning");
			if (error.data?.student) {
				setStudent(error.data.student);
				studentRef.current = error.data.student;
			}
			setMatchPercent(error.data?.match_percent || 0);
			matchPercentRef.current = error.data?.match_percent || 0;
			setMessage(error.message);
		} finally {
			setScanning(false);
		}
	}

	return <section className="page-section narrow ai-attendance-page"><p className="eyebrow">AI attendance</p><h1>Live face scanner</h1><p className="muted">Move naturally. The MediaPipe wireframe tracks your face in real time.</p><div className={`camera-stage ai-camera-stage ${visualState === "matched" ? "matched" : ""}`}><video ref={videoRef} className="camera-preview grayscale-camera" autoPlay muted playsInline /><canvas ref={canvasRef} className="face-overlay" /><div className="scan-corners" /></div><canvas ref={captureCanvasRef} hidden /><div className={`scan-hud ${visualState === "matched" ? "matched" : ""}`}><span>{visualState === "matched" ? "MATCH CONFIRMED" : "LANDMARK TRACKING"}</span><strong>{student?.name || "No student matched"}</strong><small>Roll No: {student?.roll_number || "--"} | Match: {matchPercent}% | Status: {student ? "Present" : "Waiting"}</small></div><form className="panel form-panel" onSubmit={submit}><button className="primary" type="submit" disabled={scanning || !cameraOpen}>{scanning ? "Scanning..." : "Scan face and mark present"}</button><button type="button" onClick={cameraOpen ? closeCamera : openCamera}>{cameraOpen ? "Close camera" : "Open camera"}</button>{message && <div className="message info">{message}</div>}</form></section>;
}
export default TakeAttendance;
