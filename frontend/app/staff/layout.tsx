"use client";
import { usePathname } from "next/navigation";
import { AppShell } from "@/components/shell";
export default function StaffLayout({ children }: { children: React.ReactNode }) {
  const pathname = usePathname();
  if (pathname === "/staff/login") return <>{children}</>;
  return <AppShell variant="staff">{children}</AppShell>;
}
