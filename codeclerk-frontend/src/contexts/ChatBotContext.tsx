"use client";

import { createContext, useContext, ReactNode } from 'react';
import { useResizable } from '@/hooks/useResizable';
import { ChatBotContextType } from '@/types/chat';

const ChatBotContext = createContext<ChatBotContextType | undefined>(undefined);

export function ChatBotProvider({ children }: { children: ReactNode }) {
  const { width, isResizing, startResizing } = useResizable();

  return (
    <ChatBotContext.Provider value={{ width, isResizing, startResizing }}>
      {children}
    </ChatBotContext.Provider>
  );
}

export function useChatBot() {
  const context = useContext(ChatBotContext);
  if (context === undefined) {
    throw new Error('useChatBot must be used within a ChatBotProvider');
  }
  return context;
} 