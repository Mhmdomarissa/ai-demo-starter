"use client";

import { zodResolver } from "@hookform/resolvers/zod";
import { useForm } from "react-hook-form";
import { z } from "zod";
import { Button } from "@/components/ui/button";
import { Card } from "@/components/ui/card";
import { Input } from "@/components/ui/input";

const loginSchema = z.object({
  email: z.email(),
  password: z.string().min(8)
});

type LoginFormValues = z.infer<typeof loginSchema>;

export function LoginForm() {
  const form = useForm<LoginFormValues>({
    resolver: zodResolver(loginSchema),
    defaultValues: {
      email: "",
      password: ""
    }
  });

  const onSubmit = (values: LoginFormValues) => {
    console.log("auth placeholder", values);
  };

  return (
    <Card className="space-y-4">
      <h2 className="text-lg font-semibold">Auth Placeholder</h2>
      <form className="space-y-3" onSubmit={form.handleSubmit(onSubmit)}>
        <Input placeholder="email@company.com" {...form.register("email")} />
        <Input type="password" placeholder="••••••••" {...form.register("password")} />
        <Button type="submit">Sign In</Button>
      </form>
    </Card>
  );
}
