function Login({ onLogin }) {
	return <section className="login-page"><div className="registration-card"><p className="eyebrow">Smart Attendance</p><h1>Welcome back</h1><p className="muted">Sign in to manage your classroom records.</p><form className="registration-form" onSubmit={(event) => { event.preventDefault(); onLogin?.(); }}><div className="form-group"><label>Email</label><input type="email" required placeholder="teacher@example.com" /></div><div className="form-group"><label>Password</label><input type="password" required placeholder="Enter password" /></div><button className="primary" type="submit">Sign in</button></form></div></section>;
}
export default Login;
