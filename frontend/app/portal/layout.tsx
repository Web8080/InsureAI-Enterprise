"use client";
import { AppShell } from "@/components/shell";
export default function PortalLayout({ children }: { children: React.ReactNode }) {
  return <AppShell variant="portal">{children}</AppShell>;
}
