import { IPO } from "../types";

interface IPOCardProps {
    ipo: IPO;
}

export default function IPOCard({ ipo }: IPOCardProps) {
    const prediction = ipo.prediction;

    // Determine card border/glow based on prediction
    let glowColor = "rgba(255, 255, 255, 0.05)";
    let riskBadge = <span className="risk-badge" style={{ background: 'rgba(255,255,255,0.1)', color: '#aaa', border: '1px solid #333' }}>Pending</span>;

    if (prediction) {
        if (prediction.predicted_class === "High") {
            glowColor = "rgba(16, 185, 129, 0.2)";
            riskBadge = <span className="risk-badge risk-low">High Gain Expected</span>;
        } else if (prediction.predicted_class === "Loss") {
            glowColor = "rgba(239, 68, 68, 0.2)";
            riskBadge = <span className="risk-badge risk-high">High Risk / Loss</span>;
        } else {
            glowColor = "rgba(245, 158, 11, 0.2)";
            riskBadge = <span className="risk-badge risk-moderate">{prediction.predicted_class} Gain</span>;
        }
    }

    return (
        <div className="glass-panel" style={{
            padding: '1.5rem',
            display: 'flex',
            flexDirection: 'column',
            gap: '1rem',
            transition: 'all 0.3s ease',
            cursor: 'pointer',
            boxShadow: `0 0 20px ${glowColor}`
        }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start' }}>
                <div>
                    <h3 style={{ margin: 0, fontSize: '1.25rem', marginBottom: '0.25rem' }}>{ipo.name}</h3>
                    <p style={{ margin: 0, color: 'var(--text-secondary)', fontSize: '0.875rem' }}>
                        {ipo.open_date} - {ipo.close_date}
                    </p>
                </div>
                {riskBadge}
            </div>

            <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '1rem', marginTop: '0.5rem' }}>
                <div>
                    <p style={{ margin: 0, color: 'var(--text-secondary)', fontSize: '0.75rem' }}>Price Band</p>
                    <p style={{ margin: 0, fontWeight: 600 }}>₹{ipo.offer_price_min} - ₹{ipo.offer_price_max}</p>
                </div>
                <div>
                    <p style={{ margin: 0, color: 'var(--text-secondary)', fontSize: '0.75rem' }}>Issue Size</p>
                    <p style={{ margin: 0, fontWeight: 600 }}>₹{ipo.issue_size} Cr</p>
                </div>
            </div>

            {prediction && (
                <div style={{ marginTop: '0.5rem', paddingTop: '1rem', borderTop: '1px solid var(--border)' }}>
                    <p style={{ margin: 0, color: 'var(--text-secondary)', fontSize: '0.75rem', marginBottom: '0.5rem' }}>AI Prediction Confidence</p>
                    <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '0.8rem' }}>
                        <span style={{ color: prediction.predicted_class === "Loss" ? 'var(--danger)' : 'var(--text-secondary)' }}>
                            Loss: {(prediction.prob_loss * 100).toFixed(0)}%
                        </span>
                        <span style={{ color: prediction.predicted_class === "High" ? 'var(--success)' : 'var(--text-secondary)' }}>
                            High: {(prediction.prob_high * 100).toFixed(0)}%
                        </span>
                    </div>
                    {/* Simple Progress Bar */}
                    <div style={{ height: '4px', background: '#333', borderRadius: '2px', marginTop: '0.5rem', overflow: 'hidden', display: 'flex' }}>
                        <div style={{ width: `${prediction.prob_loss * 100}%`, background: 'var(--danger)' }}></div>
                        <div style={{ width: `${prediction.prob_flat * 100}%`, background: '#888' }}></div>
                        <div style={{ width: `${prediction.prob_moderate * 100}%`, background: 'var(--warning)' }}></div>
                        <div style={{ width: `${prediction.prob_high * 100}%`, background: 'var(--success)' }}></div>
                    </div>
                </div>
            )}

            {!prediction && (
                <div style={{ marginTop: 'auto', paddingTop: '1rem' }}>
                    <p style={{ fontSize: '0.875rem', color: 'var(--text-secondary)', textAlign: 'center' }}>
                        Subscription Open
                    </p>
                </div>
            )}
        </div>
    );
}
