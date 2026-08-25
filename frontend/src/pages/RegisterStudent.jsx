import { useRef, useState } from "react";

import { detectFace, registerStudent } from "../services/api";


function RegisterStudent() {

    const [formData, setFormData] = useState({

        student_id: "",
        name: "",
        roll_number: "",
        department: "",
        section: ""

    });


    const [loading, setLoading] = useState(false);

    const [message, setMessage] = useState("");

    const [messageType, setMessageType] = useState("");
    const [countdown, setCountdown] = useState(0);
    const videoRef = useRef(null);
    const canvasRef = useRef(null);
    const overlayRef = useRef(null);

    const capturePhotos = async () => {
        const stream = await navigator.mediaDevices.getUserMedia({ video: true });
        videoRef.current.srcObject = stream;
        await new Promise((resolve) => { videoRef.current.onloadedmetadata = resolve; });
        for (let seconds = 3; seconds > 0; seconds -= 1) {
            setCountdown(seconds);
            setMessage(`Get ready... photo capture starts in ${seconds} seconds.`);
            await new Promise((resolve) => setTimeout(resolve, 1000));
        }
        setCountdown(0);
        const photos = [];
        while (photos.length < 60) {
            canvasRef.current.width = videoRef.current.videoWidth;
            canvasRef.current.height = videoRef.current.videoHeight;
            canvasRef.current.getContext("2d").drawImage(videoRef.current, 0, 0);
            const image = canvasRef.current.toDataURL("image/jpeg", 0.85);
            const detection = await detectFace(image);
            const overlay = overlayRef.current;
            overlay.width = videoRef.current.videoWidth;
            overlay.height = videoRef.current.videoHeight;
            const context = overlay.getContext("2d");
            context.clearRect(0, 0, overlay.width, overlay.height);
            if (detection.detected) {
                const { x, y, width, height } = detection.box;
                context.strokeStyle = "#22c55e";
                context.lineWidth = 4;
                context.strokeRect(x, y, width, height);
                photos.push(image);
                setMessage(`Face detected. Photo ${photos.length} of 60 captured.`);
            } else {
                setMessage("No face detected. Position your face inside the camera.");
                window.alert("No face detected. The camera will continue; show your face to capture the next photo.");
            }
            await new Promise((resolve) => setTimeout(resolve, 1000));
        }
        stream.getTracks().forEach((track) => track.stop());
        return photos;
    };


    // =====================================================
    // HANDLE INPUT
    // =====================================================

    const handleChange = (event) => {

        const {
            name,
            value
        } = event.target;


        setFormData(
            previous => ({
                ...previous,
                [name]: value
            })
        );
    };


    // =====================================================
    // SUBMIT FORM
    // =====================================================

    const handleSubmit = async (event) => {

        event.preventDefault();


        setMessage("");

        setMessageType("");


        // -------------------------------------------------
        // VALIDATION
        // -------------------------------------------------

        if (
            !formData.student_id ||
            !formData.name ||
            !formData.roll_number ||
            !formData.department ||
            !formData.section
        ) {

            setMessage(
                "Please fill all fields."
            );

            setMessageType("error");

            return;
        }


        setLoading(true);

        setMessage(
            "Starting camera... Please wait."
        );

        setMessageType("info");


        try {

            // ---------------------------------------------
            // SEND TO FLASK
            // ---------------------------------------------

            const images = await capturePhotos();
            const result = await registerStudent({ ...formData, images });


            // ---------------------------------------------
            // SUCCESS
            // ---------------------------------------------

            setMessage(
                `${result.message} ${result.photos} photos captured.`
            );

            setMessageType("success");

            if (result.duplicate_face) {
                window.alert(result.message);
            }


            // ---------------------------------------------
            // CLEAR FORM
            // ---------------------------------------------

            setFormData({

                student_id: "",
                name: "",
                roll_number: "",
                department: "",
                section: ""

            });


        } catch (error) {

            setMessage(
                error.message
            );

            setMessageType("error");

            if (error.message.toLowerCase().includes("already registered")) {
                window.alert(error.message);
            }

        } finally {

            setLoading(false);

        }
    };


    return (

        <div className="registration-page">

            <div className="camera-stage">
                <video ref={videoRef} className="camera-preview" autoPlay muted playsInline />
                <canvas ref={overlayRef} className="face-overlay" />
            </div>
            {countdown > 0 && <div className="message info">Starting in {countdown}...</div>}
            <canvas ref={canvasRef} hidden />

            <div className="registration-card">

                <div className="registration-header">

                    <h1>
                        Student Registration
                    </h1>

                    <p>
                        Register a student and capture
                        60 face images
                    </p>

                </div>


                <form
                    onSubmit={handleSubmit}
                    className="registration-form"
                >

                    {/* Student ID */}

                    <div className="form-group">

                        <label>
                            Student ID
                        </label>

                        <input
                            type="text"
                            name="student_id"
                            placeholder="Enter Student ID"
                            value={
                                formData.student_id
                            }
                            onChange={
                                handleChange
                            }
                            disabled={loading}
                        />

                    </div>


                    {/* Name */}

                    <div className="form-group">

                        <label>
                            Student Name
                        </label>

                        <input
                            type="text"
                            name="name"
                            placeholder="Enter Student Name"
                            value={
                                formData.name
                            }
                            onChange={
                                handleChange
                            }
                            disabled={loading}
                        />

                    </div>


                    {/* Roll Number */}

                    <div className="form-group">

                        <label>
                            Roll Number
                        </label>

                        <input
                            type="text"
                            name="roll_number"
                            placeholder="Enter Roll Number"
                            value={
                                formData.roll_number
                            }
                            onChange={
                                handleChange
                            }
                            disabled={loading}
                        />

                    </div>


                    {/* Department */}

                    <div className="form-group">

                        <label>
                            Department
                        </label>

                        <input
                            type="text"
                            name="department"
                            placeholder="Example: AI&DS"
                            value={
                                formData.department
                            }
                            onChange={
                                handleChange
                            }
                            disabled={loading}
                        />

                    </div>


                    {/* Section */}

                    <div className="form-group">

                        <label>
                            Section
                        </label>

                        <select
                            name="section"
                            value={
                                formData.section
                            }
                            onChange={
                                handleChange
                            }
                            disabled={loading}
                        >

                            <option value="">
                                Select Section
                            </option>

                            <option value="A">
                                A
                            </option>

                            <option value="B">
                                B
                            </option>

                            <option value="C">
                                C
                            </option>

                        </select>

                    </div>


                    {/* Button */}

                    <button
                        type="submit"
                        disabled={loading}
                    >

                        {loading
                            ? "Camera Running..."
                            : "Register Student"
                        }

                    </button>


                    {/* Message */}

                    {message && (

                        <div
                            className={
                                `message ${messageType}`
                            }
                        >

                            {message}

                        </div>

                    )}

                </form>

            </div>

        </div>

    );
}


export default RegisterStudent;