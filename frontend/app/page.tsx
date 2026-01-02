"use client";

import { useEffect, useState } from "react";
import Navbar from "./components/Navbar";
import IPOCard from "./components/IPOCard";
import { fetchIPOs } from "./lib/api";
import { IPO } from "./types";

export default function Home() {
    const [ipos, setIpos] = useState<IPO[]>([]);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        async function loadData() {
            try {
                const data = await fetchIPOs();
                setIpos(data);
            } catch (e) {
                console.error(e);
            } finally {
                setLoading(false);
            }
        }
        loadData();
    }, []);

    return (
        <main style={{ minHeight: '100vh', paddingBottom: '4rem' }}>
            <Navbar />

            <div className="container" style={{ marginTop: '3rem' }}>
                <div style={{ textAlign: 'center', marginBottom: '4rem' }}>
                    <h1 style={{ fontSize: '3.5rem', fontWeight: 800, marginBottom: '1rem', lineHeight: 1.1 }}>
                        Predict <span className="gradient-text">Listing Gains</span> <br /> with AI Precision
                    </h1>
                    <p style={{ fontSize: '1.25rem', color: 'var(--text-secondary)', maxWidth: '600px', margin: '0 auto' }}>
                        Analyze subscription demand, market sentiment, and historical data to identify winning IPOs.
                    </p>
                </div>

                {loading ? (
                    <div style={{ textAlign: 'center', padding: '4rem' }}>
                        <p className="gradient-text" style={{ fontSize: '1.5rem' }}>Loading Market Data...</p>
                    </div>
                ) : (
                    <>
                        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '2rem' }}>
                            <h2 style={{ fontSize: '1.5rem', fontWeight: 600 }}>Upcoming & Recent IPOs</h2>
                            <button className="btn btn-primary" style={{ fontSize: '0.9rem', padding: '0.5rem 1rem' }}>
                                Refresh Data
                            </button>
                        </div>

                        {ipos.length === 0 ? (
                            <div className="glass-panel" style={{ padding: '3rem', textAlign: 'center' }}>
                                <p style={{ color: 'var(--text-secondary)' }}>No active IPOs found at the moment.</p>
                                <p style={{ fontSize: '0.9rem', marginTop: '1rem' }}>
                                    (Make sure the backend is running and populated)
                                </p>
                            </div>
                        ) : (
                            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(320px, 1fr))', gap: '2rem' }}>
                                {ipos.map((ipo) => (
                                    <IPOCard key={ipo.id} ipo={ipo} />
                                ))}
                            </div>
                        )}
                    </>
                )}
            </div>
        </main>
    );
}
