"use client"

import { cn } from "@/lib/utils"

type Role = "user" | "assistant"

export interface ChatMessage {
  id: string
  role: Role
  content: string
}

export function ChatBubble({ role, content }: ChatMessage) {
  const isUser = role === "user"
  return (
    <div
      className={cn("flex w-full", isUser ? "justify-end" : "justify-start")}
      aria-label={isUser ? "Your message" : "Maya response"}
    >
      <div
        className={cn(
          "max-w-[80%] rounded-xl px-4 py-3 text-sm leading-relaxed shadow-sm",
          "motion-safe:animate-in motion-safe:fade-in-0 motion-safe:slide-in-from-bottom-1 motion-safe:duration-200",
          // User: subtle gray with border
          isUser && "bg-muted text-foreground border border-border rounded-br-sm",
          // Assistant: brand blue with white text
          !isUser && "bg-primary text-primary-foreground rounded-bl-sm",
        )}
        role="group"
      >
        <p className="whitespace-pre-wrap text-pretty">{content}</p>
      </div>
    </div>
  )
}
