import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "IPO Analytics | AI-Powered Predictions",
  description: "Predict Listing Gains for Upcoming IPOs using AI",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
