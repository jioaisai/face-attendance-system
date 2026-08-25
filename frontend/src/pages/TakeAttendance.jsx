import { useEffect, useState } from "react";
import { getStudents, markAttendance } from "../services/api";

function TakeAttendance() {
	const [students, setStudents] = useState([]);
	const [selected, setSelected] = useState("");
	const [message, setMessage] = useState("");
	const [loading, setLoading] = useState(true);
	useEffect(() => { getStudents().then((data) => setStudents(data.students)).catch((error) => setMessage(error.message)).finally(() => setLoading(false)); }, []);
	async function submit(event) { event.preventDefault(); if (!selected) return setMessage("Choose a student first."); setMessage("Saving attendance..."); try { const result = await markAttendance(selected); setMessage(result.message); } catch (error) { setMessage(error.message); } }
	return <section className="page-section narrow"><p className="eyebrow">Daily log</p><h1>Take attendance</h1><p className="muted">Record one present entry per student each day.</p><form className="panel form-panel" onSubmit={submit}><label htmlFor="student">Student</label><select id="student" value={selected} onChange={(event) => setSelected(event.target.value)} disabled={loading}><option value="">Select a student</option>{students.map((student) => <option value={student.student_id} key={student.student_id}>{student.name} ({student.student_id})</option>)}</select><button className="primary" type="submit" disabled={loading || !students.length}>{loading ? "Loading students..." : "Mark present"}</button>{message && <div className="message info">{message}</div>}</form></section>;
}
export default TakeAttendance;
