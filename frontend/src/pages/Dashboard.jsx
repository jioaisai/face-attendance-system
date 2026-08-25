import { useEffect, useState } from "react";
import { getAttendanceReport, getStudents, removeStudent } from "../services/api";

function Dashboard({ onNavigate }) {
	const [students, setStudents] = useState([]);
	const [report, setReport] = useState({ present: 0, total: 0 });
	const [error, setError] = useState("");
	const [removing, setRemoving] = useState("");

	async function handleRemove(student) {
		if (!window.confirm(`Remove ${student.name} and all 60 face photos?`)) return;
		setRemoving(student.student_id);
		setError("");
		try {
			await removeStudent(student.student_id);
			setStudents((current) => current.filter((item) => item.student_id !== student.student_id));
		} catch (requestError) {
			setError(requestError.message);
		} finally {
			setRemoving("");
		}
	}

	useEffect(() => {
		Promise.all([getStudents(), getAttendanceReport(new Date().toISOString().slice(0, 10))])
			.then(([studentData, reportData]) => {
				setStudents(studentData.students);
				setReport(reportData);
			})
			.catch((requestError) => setError(requestError.message));
	}, []);

	return (
		<section className="page-section">
			<div className="page-heading"><div><p className="eyebrow">Overview</p><h1>Attendance control room</h1><p className="muted">Keep your classroom records accurate and ready to review.</p></div><button className="primary compact" onClick={() => onNavigate("attendance")}>Mark attendance</button></div>
			{error && <div className="message error">{error}</div>}
			<div className="stats-grid">
				<div className="stat-card"><span>Registered students</span><strong>{students.length}</strong></div>
				<div className="stat-card"><span>Present today</span><strong>{report.present}</strong></div>
				<div className="stat-card"><span>Absent today</span><strong>{Math.max(students.length - report.present, 0)}</strong></div>
				<div className="stat-card"><span>Attendance entries</span><strong>{report.total}</strong></div>
			</div>
			<div className="panel"><div className="panel-heading"><h2>Recent students</h2><button className="text-button" onClick={() => onNavigate("register")}>Add student</button></div>
				{students.length === 0 ? <p className="empty-state">No students registered yet.</p> : <div className="student-list">{[...students].reverse().map((student) => <div className="student-row" key={student.student_id}><div className="avatar">{student.name.charAt(0).toUpperCase()}</div><div><strong>{student.name}</strong><span>{student.student_id} · {student.department} {student.section}</span></div><button className="remove-button" type="button" onClick={() => handleRemove(student)} disabled={removing === student.student_id}>{removing === student.student_id ? "Removing..." : "Remove"}</button></div>)}</div>}
			</div>
		</section>
	);
}
export default Dashboard;
