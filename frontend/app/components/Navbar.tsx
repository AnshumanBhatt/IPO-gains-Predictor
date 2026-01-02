import Link from "next/link";

export default function Navbar() {
    return (
        <nav className="glass-panel" style={{ borderRadius: 0, borderBottom: '1px solid var(--border)', borderTop: 'none', borderLeft: 'none', borderRight: 'none' }}>
            <div className="container" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', height: '80px' }}>
                <Link href="/" style={{ fontSize: '1.5rem', fontWeight: 700 }}>
                    IPO<span className="gradient-text">Analytics</span>
                </Link>
                <div style={{ display: 'flex', gap: '2rem' }}>
                    <Link href="/" style={{ color: 'var(--text-secondary)', fontWeight: 500 }}>Dashboard</Link>
                    <Link href="/about" style={{ color: 'var(--text-secondary)', fontWeight: 500 }}>About</Link>
                </div>
            </div>
        </nav>
    );
}
