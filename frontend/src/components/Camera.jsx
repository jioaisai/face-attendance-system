import { useEffect, useRef } from "react";

function Camera() {
	const videoRef = useRef(null);
	useEffect(() => { let stream; navigator.mediaDevices?.getUserMedia({ video: true }).then((value) => { stream = value; if (videoRef.current) videoRef.current.srcObject = value; }).catch(() => {}); return () => stream?.getTracks().forEach((track) => track.stop()); }, []);
	return <video className="camera-preview" ref={videoRef} autoPlay muted playsInline />;
}
export default Camera;
