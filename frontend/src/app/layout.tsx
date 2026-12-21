import "./globals.css";
export const metadata = { title: "Intelligent Document Processing Platform", description: "OCR, classification, structured extraction, confidence routing, human review, and searchable document operations." };
export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) { return <html lang="en"><body>{children}</body></html>; }
