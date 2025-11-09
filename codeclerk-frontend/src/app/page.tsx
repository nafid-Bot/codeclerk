"use client";

import Navbar from '@/components/Navbar';
import ChatBot from '@/components/ChatBot';
import RepositoryList from '@/components/RepositoryList';
import { ChatBotProvider, useChatBot } from '@/contexts/ChatBotContext';

export default function Home() {
  return (
    <ChatBotProvider>
      <main className="min-h-screen pt-16">
        <Navbar />
        <Content />
      </main>
    </ChatBotProvider>
  );
}

function Content() {
  const { width } = useChatBot();
  
  return (
    <>
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8" style={{ marginRight: `${width}px` }}>
        <h1 className="text-2xl font-bold mb-6">Organization Repositories</h1>
        <RepositoryList />
      </div>
      <ChatBot />
    </>
  );
}
