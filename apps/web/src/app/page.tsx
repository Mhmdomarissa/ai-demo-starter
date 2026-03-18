import { AppShell } from "@/components/layout/app-shell";
import { Card } from "@/components/ui/card";

export default function HomePage() {
  return (
    <AppShell>
      <div className="grid gap-4 md:grid-cols-2">
        <Card>
          <h2 className="text-lg font-semibold">AI Demo Starter</h2>
          <p className="mt-2 text-sm text-zinc-600">
            Start with auth, chat, files, dashboards, and API integrations without rebuilding boilerplate.
          </p>
        </Card>
        <Card>
          <h2 className="text-lg font-semibold">Template A</h2>
          <p className="mt-2 text-sm text-zinc-600">
            Keep domain logic isolated, swap providers quickly, and customize features for each new project.
          </p>
        </Card>
      </div>
    </AppShell>
  );
}
