const links = [
	["dashboard", "Dashboard"],
	["register", "Register student"],
	["attendance", "Take attendance"],
	["report", "Attendance report"]
];

function Navbar({ page, onNavigate }) {
	return (
		<header className="topbar">
			<div className="brand">
				<span className="brand-mark">SA</span>
				<span>Smart Attendance</span>
			</div>
			<nav className="nav-links" aria-label="Main navigation">
				{links.map(([id, label]) => (
					<button className={page === id ? "nav-link active" : "nav-link"} key={id} onClick={() => onNavigate(id)}>
						{label}
					</button>
				))}
			</nav>
		</header>
	);
}

export default Navbar;
