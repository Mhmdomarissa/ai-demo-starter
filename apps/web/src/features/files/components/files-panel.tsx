import { Upload } from "lucide-react";
import { Card } from "@/components/ui/card";
import { Button } from "@/components/ui/button";

export function FilesPanel() {
  return (
    <Card className="space-y-4">
      <h2 className="text-lg font-semibold">Files Placeholder</h2>
      <p className="text-sm text-zinc-600">Connect this UI to `/api/v1/files/upload` and storage workflows.</p>
      <Button type="button" variant="outline">
        <Upload className="mr-2 h-4 w-4" />
        Upload File
      </Button>
    </Card>
  );
}
