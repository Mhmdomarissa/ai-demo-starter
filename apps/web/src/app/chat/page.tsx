import { AppShell } from "@/components/layout/app-shell";
import { ChatPanel } from "@/features/chat/components/chat-panel";

export default function ChatPage() {
  return (
    <AppShell>
      <ChatPanel />
    </AppShell>
  );
}
