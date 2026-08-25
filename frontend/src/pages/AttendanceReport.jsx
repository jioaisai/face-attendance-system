import { useEffect, useState } from "react";
import { getAttendanceReport } from "../services/api";

function AttendanceReport() {
	const [selectedDate, setSelectedDate] = useState(new Date().toISOString().slice(0, 10));
	const [report, setReport] = useState({ records: [], present: 0, total: 0 });
	const [error, setError] = useState("");
	useEffect(() => { getAttendanceReport(selectedDate).then(setReport).catch((requestError) => setError(requestError.message)); }, [selectedDate]);
	return <section className="page-section"><div className="page-heading"><div><p className="eyebrow">Records</p><h1>Attendance report</h1><p className="muted">Review attendance entries by date.</p></div><input className="date-input" type="date" value={selectedDate} onChange={(event) => setSelectedDate(event.target.value)} /></div>{error && <div className="message error">{error}</div>}<div className="report-summary"><strong>{report.present}</strong><span>present on {selectedDate}</span></div><div className="panel table-wrap"><table><thead><tr><th>Student</th><th>Student ID</th><th>Time</th><th>Status</th></tr></thead><tbody>{report.records.length ? report.records.map((record, index) => <tr key={`${record.student_id}-${index}`}><td>{record.name}</td><td>{record.student_id}</td><td>{record.time}</td><td><span className="status">{record.status}</span></td></tr>) : <tr><td colSpan="4" className="empty-state">No attendance recorded for this date.</td></tr>}</tbody></table></div></section>;
}
export default AttendanceReport;
