"use client";

import { useState } from "react";
import { Button } from "@/components/ui/button";
import { Card } from "@/components/ui/card";
import { Input } from "@/components/ui/input";

export function ChatPanel() {
  const [message, setMessage] = useState("");

  return (
    <Card className="space-y-4">
      <h2 className="text-lg font-semibold">Chat Placeholder</h2>
      <p className="text-sm text-zinc-600">Wire this panel to `/api/v1/chat` and adapt prompts/tools for your project.</p>
      <div className="flex gap-2">
        <Input value={message} onChange={(event) => setMessage(event.target.value)} placeholder="Ask something..." />
        <Button type="button" variant="secondary">
          Send
        </Button>
      </div>
    </Card>
  );
}
