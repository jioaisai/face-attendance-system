const API_BASE_URL =
    import.meta.env.VITE_API_BASE_URL ||
    "/api";


// =========================================================
// CHECK BACKEND
// =========================================================

export async function checkBackend() {

    const response = await fetch(
        `${API_BASE_URL}/health`
    );

    return await response.json();
}


// =========================================================
// REGISTER STUDENT
// =========================================================

export async function registerStudent(
    studentData
) {

    const response = await fetch(
        `${API_BASE_URL}/registration/register`,
        {
            method: "POST",

            headers: {
                "Content-Type": "application/json",
            },

            body: JSON.stringify(
                studentData
            ),
        }
    );


    const data = await response.json();


    if (!response.ok) {

        throw new Error(
            data.message ||
            "Registration failed."
        );
    }


    return data;
}

export function detectFace(image) {
    return request("/registration/detect-face", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ image })
    });
}

async function request(path, options = {}) {
    const response = await fetch(`${API_BASE_URL}${path}`, options);
    const data = await response.json();
    if (!response.ok) {
        const error = new Error(data.message || "Request failed.");
        error.data = data;
        throw error;
    }
    return data;
}

export function getStudents() {
    return request("/registration/students");
}

export function removeStudent(studentId) {
    return request(`/registration/students/${encodeURIComponent(studentId)}`, {
        method: "DELETE"
    });
}

export function markAttendance(student_id) {
    return request("/attendance/mark", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ student_id })
    });
}

export function getAttendanceReport(date) {
    return request(`/attendance/report?date=${encodeURIComponent(date)}`);
}

export function scanAttendance(image) {
    return request("/attendance/scan", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ image })
    });
}