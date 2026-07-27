import type { Metadata } from "next";
import "./globals.css";
import { AppProviders } from "@/providers/AppProviders";
import { Navbar } from "@/components/layout/Navbar";
import { Footer } from "@/components/layout/Footer";

export const metadata: Metadata = {
  title: "VeriNews AI",
  description: "Evidence-based AI news verification and misinformation detection.",
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en">
      <body>
        <AppProviders>
          <Navbar />
          <main className="min-h-[calc(100vh-148px)]">{children}</main>
          <Footer />
        </AppProviders>
      </body>
    </html>
  );
}
