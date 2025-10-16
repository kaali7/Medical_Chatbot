"use client"

export function TypingIndicator() {
  return (
    <div
      className="mt-2 inline-flex items-center gap-2 rounded-full bg-muted px-3 py-1 text-xs text-muted-foreground"
      role="status"
      aria-live="polite"
      aria-label="Maya is typing"
    >
      <span className="font-medium">Maya is typing…</span>
      <span className="inline-flex items-center gap-1">
        <span className="block size-1.5 rounded-full bg-muted-foreground/70 animate-bounce [animation-delay:-0.2s]" />
        <span className="block size-1.5 rounded-full bg-muted-foreground/70 animate-bounce [animation-delay:-0.1s]" />
        <span className="block size-1.5 rounded-full bg-muted-foreground/70 animate-bounce" />
      </span>
    </div>
  )
}
