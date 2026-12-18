import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: { default: "InsureAI Enterprise - Insurance, handled with care", template: "%s | InsureAI Enterprise" },
  description: "InsureAI Enterprise is the operating system for a single insurer: customer portal, claims, underwriting, fraud risk signals, AI governance, security and audit, with humans making every consequential decision.",
  keywords: ["insurance", "claims", "underwriting", "customer portal", "AI governance", "enterprise insurance platform"],
  openGraph: { title: "InsureAI Enterprise", description: "Insurance operations with AI assistance and human decisions.", type: "website" },
  robots: { index: true, follow: true },
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return <html lang="en-GB"><body>{children}</body></html>;
}
