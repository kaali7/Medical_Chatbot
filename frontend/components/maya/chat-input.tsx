"use client"

import type React from "react"

import { useCallback } from "react"
import { Button } from "@/components/ui/button"
import { cn } from "@/lib/utils"

interface ChatInputProps {
  value: string
  disabled?: boolean
  onChange: (v: string) => void
  onSend: () => void
  onClear?: () => void
  canClear?: boolean
  className?: string
}

export function ChatInput({ value, disabled, onChange, onSend, onClear, canClear, className }: ChatInputProps) {
  const handleKeyDown = useCallback(
    (e: React.KeyboardEvent<HTMLTextAreaElement>) => {
      if (e.key === "Enter" && !e.shiftKey) {
        e.preventDefault()
        if (!disabled && value.trim().length > 0) {
          onSend()
        }
      }
    },
    [disabled, onSend, value],
  )

  return (
    <div
      className={cn("rounded-xl border border-border bg-card p-4 shadow-sm", className)}
      role="form"
      aria-label="Chat input"
    >
      <label htmlFor="message" className="sr-only">
        Your message to Maya
      </label>
      <textarea
        id="message"
        value={value}
        onChange={(e) => onChange(e.target.value)}
        onKeyDown={handleKeyDown}
        placeholder="Type your medical question here. Press Enter to send, Shift+Enter for a new line."
        className="min-h-[120px] w-full resize-y rounded-lg border border-border bg-background px-3 py-2 text-sm outline-none focus-visible:ring-2 focus-visible:ring-ring"
        aria-disabled={disabled}
        disabled={disabled}
      />
      <div className="mt-3 flex items-center justify-between">
        <div className="text-xs text-muted-foreground">
          Note: Maya provides information and is not a substitute for professional medical advice.
        </div>
        <div className="flex items-center gap-2">
          {onClear && (
            <Button
              type="button"
              variant="secondary"
              onClick={onClear}
              disabled={!canClear || disabled}
              aria-label="Clear chat"
            >
              Clear
            </Button>
          )}
          <Button
            type="button"
            onClick={onSend}
            disabled={disabled || value.trim().length === 0}
            aria-label="Send message"
          >
            Send
          </Button>
        </div>
      </div>
    </div>
  )
}
