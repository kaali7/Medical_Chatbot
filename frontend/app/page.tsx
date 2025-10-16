"use client"

import { useEffect, useMemo, useRef, useState } from "react"
import { ChatBubble, type ChatMessage } from "@/components/maya/chat-bubble"
import { ChatInput } from "@/components/maya/chat-input"
import { TypingIndicator } from "@/components/maya/typing-indicator"
import { useToast } from "@/hooks/use-toast"
import { v4 as uuid } from "uuid"
import { ThemeToggle } from "@/components/theme-toggle"
import { Progress } from "@/components/ui/progress"
import { Badge } from "@/components/ui/badge"
import { Shield, Heart, Zap, Sparkles, Trash, Brain, Send } from "lucide-react"

// Define the expected response type from backend
interface BackendResponse {
  answer: string;
  sources?: string[];
  confidence?: number;
}

export default function Page() {
  const [messages, setMessages] = useState<ChatMessage[]>([])
  const [input, setInput] = useState("")
  const [isTyping, setIsTyping] = useState(false)
  const { toast } = useToast()
  const messagesEndRef = useRef<HTMLDivElement>(null)
  const chatContainerRef = useRef<HTMLDivElement>(null)

  const hasMessages = messages.length > 0

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({
      behavior: "smooth",
      block: "end"
    })
  }, [messages, isTyping])

  const sendMessage = async () => {
    const content = input.trim()
    if (!content) return

    const userMsg: ChatMessage = { id: uuid(), role: "user", content }
    setMessages((prev) => [...prev, userMsg])
    setInput("")
    setIsTyping(true)

    try {
      console.log("Sending request to backend...")

      const response = await fetch("http://127.0.0.1:8000/chat", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          token: "user123token",
          question: content
        }),
      })

      console.log("Response status:", response.status)

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status} - ${response.statusText}`)
      }

      const data = await response.json()
      console.log("Backend response:", data)

      const reply: ChatMessage = {
        id: uuid(),
        role: "assistant",
        content: data.answer || "I apologize, but I couldn't generate a response. Please try again.",
      }

      setMessages((prev) => [...prev, reply])

    } catch (err: any) {
      console.error("Detailed error:", err)

      // More specific error messages
      let errorMessage = "Thanks for your question. While I can provide general medical information, please consult a healthcare professional for diagnosis or treatment."

      if (err.name === 'TypeError' && err.message.includes('Failed to fetch')) {
        errorMessage = "Unable to connect to the medical knowledge base. Please check if the backend server is running and try again."
      } else if (err.message.includes('HTTP error')) {
        errorMessage = `Server error: ${err.message}. Please try again later.`
      }

      const errorReply: ChatMessage = {
        id: uuid(),
        role: "assistant",
        content: errorMessage,
      }

      setMessages((prev) => [...prev, errorReply])

      toast({
        variant: "destructive",
        title: "Connection error",
        description: "Unable to reach Maya backend service.",
      })
    } finally {
      setIsTyping(false)
    }
  }

  const clearChat = () => {
    setMessages([])
    setInput("")
  }

  const quickQuestions = [
    "What are common cold symptoms?",
    "How to manage stress?",
    "Benefits of regular exercise",
    "Healthy eating tips"
  ]

  const header = useMemo(
    () => (
      <header className="sticky top-0 z-20 border-b border-blue-200/20 bg-gradient-to-r from-blue-50 to-indigo-50 dark:from-blue-950/30 dark:to-indigo-950/30 backdrop-blur-xl supports-[backdrop-filter]:bg-background/80">
        <div className="mx-auto max-w-4xl px-4 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-3">
              <div className="relative">
                <div className="w-12 h-12 bg-gradient-to-br from-blue-500 to-purple-600 rounded-2xl flex items-center justify-center shadow-lg">
                  <Heart className="w-6 h-6 text-white" />
                </div>
                <div className="absolute -top-1 -right-1 w-4 h-4 bg-green-400 rounded-full border-2 border-white dark:border-gray-900 animate-pulse"></div>
              </div>
              <div>
                <h1 className="text-2xl font-bold bg-gradient-to-r from-blue-600 to-purple-600 bg-clip-text text-transparent">
                  Maya Medical AI
                </h1>
                <p className="text-sm text-blue-600/70 dark:text-blue-400/70 font-medium">
                  Your compassionate health companion
                </p>
              </div>
            </div>
            <div className="flex items-center gap-4">
              <ThemeToggle />
            </div>
          </div>
        </div>
      </header>
    ),
    [],
  )

  return (
    <main className="h-dvh bg-gradient-to-br from-slate-50 via-blue-50 to-indigo-50 dark:from-gray-900 dark:via-blue-950/20 dark:to-purple-950/20 text-foreground flex flex-col overflow-hidden">
      {/* Animated background elements */}
      <div className="absolute inset-0 overflow-hidden pointer-events-none">
        <div className="absolute top-1/4 left-1/4 w-32 h-32 bg-blue-200/20 rounded-full blur-3xl animate-pulse"></div>
        <div className="absolute bottom-1/3 right-1/4 w-40 h-40 bg-purple-200/20 rounded-full blur-3xl animate-pulse delay-1000"></div>
        <div className="absolute top-1/2 right-1/3 w-24 h-24 bg-indigo-200/20 rounded-full blur-3xl animate-pulse delay-500"></div>
      </div>

      {header}

      {isTyping && (
        <div className="relative z-10 mx-auto max-w-4xl px-4 w-full">
          <div className="h-1.5 w-full overflow-hidden rounded-full bg-blue-100 dark:bg-blue-900/30 backdrop-blur">
            <Progress value={66} className="[&>div]:animate-pulse [&>div]:bg-gradient-to-r [&>div]:from-blue-500 [&>div]:to-purple-500" />
          </div>
        </div>
      )}

      {/* Main chat area */}
      <section className="relative z-10 flex-1 flex flex-col mx-auto max-w-4xl w-full px-4 py-4 overflow-hidden">
        {/* Scrollable chat messages container */}
        <div
          ref={chatContainerRef}
          className="flex-1 overflow-y-auto mb-4 rounded-2xl border border-blue-200/30 bg-white/70 dark:bg-gray-800/70 backdrop-blur-xl shadow-xl p-6"
          aria-label="Chat history"
        >
          {/* Welcome message with quick questions */}
          {!hasMessages && (
            <div className="h-full flex flex-col items-center justify-center text-center space-y-8">
              <div className="space-y-4">
                <div className="flex justify-center">
                  <div className="w-20 h-20 bg-gradient-to-br from-blue-400 to-purple-500 rounded-3xl flex items-center justify-center shadow-2xl">
                    <Brain className="w-10 h-10 text-white" />
                  </div>
                </div>
                <div className="space-y-3">
                  <h2 className="text-2xl font-bold bg-gradient-to-r from-blue-600 to-purple-600 bg-clip-text text-transparent">
                    Welcome to Maya Medical AI
                  </h2>
                  <p className="text-gray-600 dark:text-gray-300 max-w-md">
                    I'm here to provide general health information and guidance.
                    Remember, I'm an AI assistant—always consult healthcare professionals for medical advice.
                  </p>
                </div>

                {/* Quick questions grid */}
                <div className="grid grid-cols-1 sm:grid-cols-2 gap-3 max-w-lg">
                  {quickQuestions.map((question, index) => (
                    <button
                      key={index}
                      onClick={() => setInput(question)}
                      className="p-3 text-sm text-left bg-white/80 dark:bg-gray-700/80 hover:bg-blue-50 dark:hover:bg-blue-900/20 border border-blue-200/30 dark:border-blue-700/30 rounded-xl transition-all duration-200 hover:scale-105 hover:shadow-md group"
                    >
                      <div className="flex items-center gap-2">
                        <Sparkles className="w-4 h-4 text-blue-500 group-hover:text-purple-500 transition-colors" />
                        <span className="text-gray-700 dark:text-gray-200 group-hover:text-blue-600 dark:group-hover:text-blue-300">
                          {question}
                        </span>
                      </div>
                    </button>
                  ))}
                </div>
              </div>
            </div>
          )}

          {/* Messages */}
          {hasMessages && (
            <div className="flex flex-col gap-4">
              {messages.map((m) => (
                <ChatBubble
                  key={m.id}
                  {...m}
                  className="w-full max-w-full"
                />
              ))}
              {isTyping && (
                <div className="w-full max-w-full animate-fade-in">
                  <div className="rounded-2xl bg-gradient-to-r from-blue-50 to-purple-50 dark:from-blue-900/20 dark:to-purple-900/20 border border-blue-200/30 dark:border-blue-700/30 p-4 shadow-sm">
                    <div className="flex items-center gap-3">
                      <div className="w-8 h-8 bg-gradient-to-br from-blue-500 to-purple-500 rounded-full flex items-center justify-center shadow-md">
                        <Zap className="w-4 h-4 text-white" />
                      </div>
                      <div className="flex-1">
                        <TypingIndicator />
                        <p className="text-xs text-blue-600/70 dark:text-blue-400/70 mt-1">
                          Maya is thinking...
                        </p>
                      </div>
                    </div>
                  </div>
                </div>
              )}
              <div ref={messagesEndRef} />
            </div>
          )}
        </div>

        {/* Fixed input area - UPDATED DESIGN */}
        <div className="flex-shrink-0 bg-transparent pt-4 pb-2">
          <div className="relative">

            {/* Compact rounded input box */}
            <div className="relative flex items-center gap-2">
              {/* Clear Button */}
              <button
                onClick={clearChat}
                disabled={!hasMessages}
                className="flex-shrink-0 w-12 h-12 bg-gradient-to-br from-blue-500 to-purple-500 rounded-full flex items-center justify-center shadow-lg hover:shadow-xl transition-all duration-200 disabled:opacity-50 disabled:cursor-not-allowed disabled:hover:scale-100 hover:scale-105 group"
              >
                <Trash className="w-4 h-4 text-red-500 group-hover:scale-110 transition-transform" />
              </button>

              {/* Main input box */}
              <div className="flex-1 relative">
                <input
                  value={input}
                  onChange={(e) => setInput(e.target.value)}
                  onKeyPress={(e) => e.key === 'Enter' && sendMessage()}
                  placeholder="Type your health question here..."
                  disabled={isTyping}
                  className="w-full h-12 px-5 pr-16 bg-white/90 dark:bg-gray-800/90 backdrop-blur-xl border-2 border-blue-200/50 dark:border-blue-700/30 rounded-2xl shadow-lg focus:outline-none focus:border-blue-400 dark:focus:border-blue-500 focus:ring-4 focus:ring-blue-200/30 dark:focus:ring-blue-500/20 transition-all duration-200 placeholder:text-gray-500 dark:placeholder:text-gray-400 text-sm"
                />

                {/* Character count */}
                {input.length > 0 && (
                  <div className="absolute right-14 top-1/2 transform -translate-y-1/2">
                    <div className="text-xs text-gray-400 bg-white/80 dark:bg-gray-700/80 px-2 py-1 rounded-full">
                      {input.length}/500
                    </div>
                  </div>
                )}
              </div>

              {/* Send button */}
              <button
                onClick={sendMessage}
                disabled={!input.trim() || isTyping}
                className="flex-shrink-0 w-12 h-12 bg-gradient-to-br from-blue-500 to-purple-500 rounded-full flex items-center justify-center shadow-lg hover:shadow-xl transition-all duration-200 disabled:opacity-50 disabled:cursor-not-allowed disabled:hover:scale-100 hover:scale-105 group"
              >
                <Send className="w-4 h-4 text-white group-hover:scale-110 transition-transform" />
              </button>
            </div>

          </div>
        </div>
      </section>
    </main>
  )
}