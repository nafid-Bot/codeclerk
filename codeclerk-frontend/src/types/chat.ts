export interface ChatMessage {
  id: string;
  content: string;
  type: "user" | "assistant";
  timestamp: Date;
  metadata?: {
    repository?: string;
    filePath?: string;
    lineNumbers?: {
      start: number;
      end: number;
    };
  };
}

export interface ChatBotContextType {
  width: number;
  isResizing: boolean;
  startResizing: () => void;
}
