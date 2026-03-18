import { Card } from "@/components/ui/card";

export function DashboardOverview() {
  return (
    <div className="grid gap-4 md:grid-cols-3">
      <Card>
        <h3 className="text-sm font-semibold text-zinc-700">Active Chats</h3>
        <p className="mt-2 text-2xl font-bold">0</p>
      </Card>
      <Card>
        <h3 className="text-sm font-semibold text-zinc-700">Processed Files</h3>
        <p className="mt-2 text-2xl font-bold">0</p>
      </Card>
      <Card>
        <h3 className="text-sm font-semibold text-zinc-700">Pending Jobs</h3>
        <p className="mt-2 text-2xl font-bold">0</p>
      </Card>
    </div>
  );
}
