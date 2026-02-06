import type { ReactNode } from "react";

export const metadata = {
  title: "Masjid Admin",
  description: "Mosque administration portal",
};

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="en">
      <body style={{ fontFamily: "system-ui", margin: 0, background: "#f8fafc" }}>
        <header style={{ background: "#0f766e", color: "white", padding: "16px 24px" }}>
          <h1 style={{ margin: 0 }}>Masjid Admin Portal</h1>
        </header>
        <main style={{ padding: 24 }}>{children}</main>
      </body>
    </html>
  );
}
