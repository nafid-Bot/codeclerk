"use client";

import { useState, useRef } from "react";
import { useChatBot } from "@/contexts/ChatBotContext";
import { ChatMessage } from "@/types/chat";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import { shareToSlack } from "@/utils/slack";

interface CodeBlockProps {
  inline?: boolean;
  className?: string;
  children?: React.ReactNode;
}

const CodeBlock = ({
  inline,
  className,
  children,
  ...props
}: CodeBlockProps & React.HTMLAttributes<HTMLElement>) => {
  const match = /language-(\w+)/.exec(className || "");

  return (
    <code
      className={`${
        inline
          ? "bg-gray-200 dark:bg-gray-700 px-1 py-0.5 rounded font-mono text-sm break-words"
          : match
          ? "block bg-gray-200 dark:bg-gray-700 p-2 rounded-md font-mono text-sm overflow-x-auto whitespace-pre-wrap"
          : "bg-gray-200 dark:bg-gray-700 px-1 py-0.5 rounded font-mono text-sm break-words"
      }`}
      {...props}
    >
      {children}
    </code>
  );
};

export default function ChatBot() {
  const { width, isResizing, startResizing } = useChatBot();
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [input, setInput] = useState("");
  const [isLoading, setIsLoading] = useState(false);
  const messagesEndRef = useRef<HTMLDivElement>(null);
  const [usePlugin, setUsePlugin] = useState(true);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!input.trim() || isLoading) return;

    const userMessage: ChatMessage = {
      id: Date.now().toString(),
      content: input.trim(),
      type: "user",
      timestamp: new Date(),
    };

    setMessages((prev) => [...prev, userMessage]);
    setInput("");
    setIsLoading(true);
    scrollToBottom();

    try {
      const response = await fetch(
        `${process.env.CODECLERK_BACKEND_URL}/plugin-query`,
        {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ user_query: input.trim() }),
        }
      );

      const data = await response.json();

      // Format vector response
      const content = usePlugin
        ? data.answer
        : formatVectorResponse(data.context);

      const assistantMessage: ChatMessage = {
        id: (Date.now() + 1).toString(),
        content,
        type: "assistant",
        timestamp: new Date(),
      };

      setMessages((prev) => [...prev, assistantMessage]);
      scrollToBottom();
    } catch (error) {
      console.error(error);
      const errorMessage: ChatMessage = {
        id: (Date.now() + 1).toString(),
        content: "Sorry, there was an error processing your request.",
        type: "assistant",
        timestamp: new Date(),
      };
      setMessages((prev) => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  const handleShare = async (message: ChatMessage) => {
    const userMessage = messages.find(
      (m) => m.type === "user" && m.timestamp < message.timestamp
    );

    if (!userMessage) return;

    try {
      await shareToSlack({
        question: userMessage.content,
        answer: message.content,
        isPlugin: usePlugin,
        metadata: message.metadata,
      });

      // Show success message
      const status = document.getElementById(`share-status-${message.id}`);
      if (status) {
        status.style.opacity = "1";
        setTimeout(() => {
          status.style.opacity = "0";
        }, 2000);
      }
    } catch (error) {
      console.error(error);
      alert("Failed to share to Slack");
    }
  };

  return (
    <div
      className={`fixed right-0 top-16 h-[calc(100vh-4rem)] border-l border-gray-200 dark:border-gray-800 bg-background flex ${
        isResizing ? "select-none" : ""
      }`}
      style={{ width: `${width}px` }}
    >
      <div
        className={`w-1 hover:bg-blue-500 ${isResizing ? "bg-blue-500" : ""}`}
        onMouseDown={startResizing}
        style={{ cursor: "col-resize", touchAction: "none" }}
      />
      <div className="flex-1 flex flex-col h-full p-4">
        <div className="flex-none">
          <h2 className="text-lg font-semibold mb-4 truncate">
            Project Assistant
          </h2>
        </div>
        <div className="flex-1 overflow-y-auto mb-4 bg-gray-50 dark:bg-gray-900 rounded-lg p-4">
          <div className="space-y-4">
            {messages.map((message) => (
              <div
                key={message.id}
                className={`p-3 rounded-lg ${
                  message.type === "user"
                    ? "bg-blue-100 dark:bg-blue-900 ml-8"
                    : "bg-gray-100 dark:bg-gray-800 mr-8"
                }`}
              >
                {message.type === "user" ? (
                  <p className="text-sm mb-2">{message.content}</p>
                ) : (
                  <div className="prose prose-sm dark:prose-invert max-w-none">
                    <ReactMarkdown
                      remarkPlugins={[remarkGfm]}
                      components={{
                        code: CodeBlock,
                        p: ({ children }) => <p className="mb-2">{children}</p>,
                        ul: ({ children }) => (
                          <ul className="list-disc pl-4 mb-2">{children}</ul>
                        ),
                        ol: ({ children }) => (
                          <ol className="list-decimal pl-4 mb-2">{children}</ol>
                        ),
                        li: ({ children }) => (
                          <li className="mb-1">{children}</li>
                        ),
                      }}
                    >
                      {message.content}
                    </ReactMarkdown>
                  </div>
                )}
                {message.type === "assistant" && (
                  <div className="flex justify-end mt-2 items-center gap-2">
                    <span
                      id={`share-status-${message.id}`}
                      className="text-xs text-green-500 opacity-0 transition-opacity duration-200"
                    >
                      Shared!
                    </span>
                    <button
                      onClick={() => handleShare(message)}
                      className="text-xs text-blue-500 hover:underline flex items-center gap-1"
                    >
                      <svg
                        className="w-4 h-4"
                        fill="none"
                        stroke="currentColor"
                        viewBox="0 0 24 24"
                      >
                        <path
                          strokeLinecap="round"
                          strokeLinejoin="round"
                          strokeWidth={2}
                          d="M8.684 13.342C8.886 12.938 9 12.482 9 12c0-.482-.114-.938-.316-1.342m0 2.684a3 3 0 110-2.684m0 2.684l6.632 3.316m-6.632-6l6.632-3.316m0 0a3 3 0 105.367-2.684 3 3 0 00-5.367 2.684zm0 9.316a3 3 0 105.368 2.684 3 3 0 00-5.368-2.684z"
                        />
                      </svg>
                      Share response
                    </button>
                  </div>
                )}
              </div>
            ))}
            {isLoading && (
              <div className="flex justify-center">
                <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-blue-500"></div>
              </div>
            )}
            <div ref={messagesEndRef} />
          </div>
        </div>
        <form onSubmit={handleSubmit} className="flex flex-col gap-2">
          <div className="flex items-center gap-2 text-sm mb-2">
            <button
              type="button"
              onClick={() => setUsePlugin(true)}
              className={`px-3 py-1 rounded-md ${
                usePlugin
                  ? "bg-blue-500 text-white"
                  : "bg-gray-100 dark:bg-gray-800 hover:bg-gray-200 dark:hover:bg-gray-700"
              }`}
            >
              Refined
            </button>
            <button
              type="button"
              onClick={() => setUsePlugin(false)}
              className={`px-3 py-1 rounded-md ${
                !usePlugin
                  ? "bg-blue-500 text-white"
                  : "bg-gray-100 dark:bg-gray-800 hover:bg-gray-200 dark:hover:bg-gray-700"
              }`}
            >
              Raw Context
            </button>
          </div>
          <div className="flex items-center gap-2">
            <input
              type="text"
              value={input}
              onChange={(e) => setInput(e.target.value)}
              placeholder="Interact with codebase..."
              className="flex-1 px-3 py-2 rounded-md bg-gray-100 dark:bg-gray-800"
              disabled={isLoading}
            />
            <button
              type="submit"
              disabled={isLoading}
              className="p-2 rounded-md bg-blue-500 text-white hover:bg-blue-600 disabled:bg-blue-300 disabled:cursor-not-allowed"
            >
              Send
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}

function formatVectorResponse(context: string) {
  if (!context) return "No relevant information found.";

  // Split into sections
  const sections = context.split("\n    ").filter(Boolean);

  // Format each section
  return sections
    .map((section) => {
      if (
        section.startsWith("Vector Search Results:") ||
        section.startsWith("Direct File Search Results:")
      ) {
        const [title, ...items] = section.split("\n");
        return `### ${title.trim()}\n\n${items.join("\n").trim()}`;
      }
      return section.trim();
    })
    .join("\n\n");
}
