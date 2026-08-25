import { useState } from "react";

import { registerStudent } from "../services/api";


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

            const result =
                await registerStudent(
                    formData
                );


            // ---------------------------------------------
            // SUCCESS
            // ---------------------------------------------

            setMessage(
                `${result.message} ${result.photos} photos captured.`
            );

            setMessageType("success");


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

        } finally {

            setLoading(false);

        }
    };


    return (

        <div className="registration-page">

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