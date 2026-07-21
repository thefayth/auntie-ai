import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Auntie AI | Context-built brand office",
  description: "A universal Codex brand office that reads a project, directs a specialist team, and produces an implementation-ready website brand kit.",
  icons: { icon: "/favicon.svg", shortcut: "/favicon.ico", apple: "/apple-touch-icon.png" },
  openGraph: {
    title: "Auntie AI | Context-built brand office",
    description: "Paste the project. Run the office. Leave with a unique, implementation-ready brand system.",
    images: ["/og.png"],
  },
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return <html lang="en"><body>{children}</body></html>;
}
