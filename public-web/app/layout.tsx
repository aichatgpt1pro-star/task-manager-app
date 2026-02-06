import type { ReactNode } from "react";

export const metadata = {
  title: "Masjid Noor",
  description: "Community mosque platform",
};

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="en">
      <body style={{ fontFamily: "system-ui", margin: 0, color: "#0f172a" }}>
        <header style={{ padding: "20px 32px", background: "#0f766e", color: "white" }}>
          <h1 style={{ margin: 0 }}>Masjid Noor</h1>
          <p style={{ margin: "6px 0 0" }}>Prayer times, events, and donations</p>
        </header>
        <main style={{ padding: 32 }}>{children}</main>
      </body>
    </html>
  );
}
