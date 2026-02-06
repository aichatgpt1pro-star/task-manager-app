const prayerTimes = [
  { name: "Fajr", time: "05:12" },
  { name: "Dhuhr", time: "12:38" },
  { name: "Asr", time: "15:56" },
  { name: "Maghrib", time: "18:21" },
  { name: "Isha", time: "19:45" },
];

const announcements = [
  "Community iftar every Saturday in Ramadan.",
  "Volunteer day this Sunday at 10 AM.",
];

const events = [
  { title: "Youth Circle", time: "Friday 8 PM" },
  { title: "Qur'an Class", time: "Monday 7 PM" },
];

export default function HomePage() {
  return (
    <div style={{ display: "grid", gap: 24 }}>
      <section style={{ display: "grid", gap: 12 }}>
        <h2>Today&apos;s Prayer Times</h2>
        <div style={{ display: "flex", gap: 16, flexWrap: "wrap" }}>
          {prayerTimes.map((item) => (
            <div key={item.name} style={{ background: "#f1f5f9", padding: 12, borderRadius: 10, minWidth: 120 }}>
              <strong>{item.name}</strong>
              <p style={{ margin: "4px 0 0", fontSize: 18 }}>{item.time}</p>
            </div>
          ))}
        </div>
      </section>
      <section style={{ display: "grid", gap: 12 }}>
        <h2>Announcements</h2>
        <ul style={{ margin: 0, paddingLeft: 18 }}>
          {announcements.map((item) => (
            <li key={item}>{item}</li>
          ))}
        </ul>
      </section>
      <section style={{ display: "grid", gap: 12 }}>
        <h2>Upcoming Events</h2>
        <div style={{ display: "grid", gap: 8 }}>
          {events.map((event) => (
            <div key={event.title} style={{ background: "#ecfeff", padding: 12, borderRadius: 10 }}>
              <strong>{event.title}</strong>
              <p style={{ margin: "4px 0 0" }}>{event.time}</p>
            </div>
          ))}
        </div>
      </section>
      <section style={{ background: "#0f766e", color: "white", padding: 20, borderRadius: 12 }}>
        <h2>Support the Mosque</h2>
        <p>Donate to keep community programs running and expand services.</p>
        <button style={{ padding: "10px 16px", borderRadius: 8, border: "none", background: "white", color: "#0f766e", fontWeight: 600 }}>
          Donate Now
        </button>
      </section>
    </div>
  );
}
