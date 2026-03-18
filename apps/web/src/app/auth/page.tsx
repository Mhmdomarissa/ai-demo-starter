import { AppShell } from "@/components/layout/app-shell";
import { LoginForm } from "@/features/auth/components/login-form";

export default function AuthPage() {
  return (
    <AppShell>
      <div className="mx-auto max-w-md">
        <LoginForm />
      </div>
    </AppShell>
  );
}
