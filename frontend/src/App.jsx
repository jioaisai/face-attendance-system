import "./App.css";
import { useState } from "react";
import Navbar from "./components/Navbar";
import Dashboard from "./pages/Dashboard";
import RegisterStudent from "./pages/RegisterStudent";
import TakeAttendance from "./pages/TakeAttendance";
import AttendanceReport from "./pages/AttendanceReport";


function App() {
    const [page, setPage] = useState("dashboard");

    const content = {
        dashboard: <Dashboard onNavigate={setPage} />,
        register: <RegisterStudent />,
        attendance: <TakeAttendance />,
        report: <AttendanceReport />
    }[page];

    return (
        <div className="app-shell">
            <Navbar page={page} onNavigate={setPage} />
            <main className="app-content">{content}</main>
        </div>
    );

}


export default App;