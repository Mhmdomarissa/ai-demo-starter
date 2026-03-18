import { AppShell } from "@/components/layout/app-shell";
import { FilesPanel } from "@/features/files/components/files-panel";

export default function FilesPage() {
  return (
    <AppShell>
      <FilesPanel />
    </AppShell>
  );
}
