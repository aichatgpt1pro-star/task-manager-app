const cards = [
  { title: "Donations", value: "SAR 125,400", note: "Last 30 days" },
  { title: "Recurring Donors", value: "312", note: "Active" },
  { title: "Devices Online", value: "28", note: "Last heartbeat" },
  { title: "Campaigns", value: "14", note: "Active" },
];

export default function AdminDashboard() {
  return (
    <section>
      <h2 style={{ marginBottom: 16 }}>Overview</h2>
      <div style={{ display: "grid", gap: 16, gridTemplateColumns: "repeat(auto-fit, minmax(200px, 1fr))" }}>
        {cards.map((card) => (
          <div key={card.title} style={{ background: "white", padding: 16, borderRadius: 12, boxShadow: "0 1px 4px rgba(15, 23, 42, 0.08)" }}>
            <h3 style={{ margin: "0 0 8px" }}>{card.title}</h3>
            <p style={{ fontSize: 24, margin: "0 0 8px" }}>{card.value}</p>
            <span style={{ color: "#475569" }}>{card.note}</span>
          </div>
        ))}
      </div>
      <section style={{ marginTop: 24 }}>
        <h2>Action Center</h2>
        <ul style={{ paddingLeft: 18 }}>
          <li>Review pending prayer timetable upload.</li>
          <li>Approve community announcement for Friday khutbah.</li>
          <li>Connect Stripe for a new mosque tenant.</li>
        </ul>
      </section>
    </section>
  );
}
