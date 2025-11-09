interface SlackBlock {
  type: "header" | "section" | "context";
  text?: {
    type: "plain_text" | "mrkdwn";
    text: string;
  };
  elements?: Array<{
    type: "mrkdwn";
    text: string;
  }>;
}

interface SlackSharePayload {
  question: string;
  answer: string;
  isPlugin?: boolean;
  metadata?: {
    repository?: string;
    filePath?: string;
    lineNumbers?: {
      start: number;
      end: number;
    };
  };
}

export async function shareToSlack(payload: SlackSharePayload) {
  const blocks: SlackBlock[] = [
    {
      type: "header",
      text: {
        type: "plain_text",
        text: "💡 Code Assistant Insight",
      },
    },
    {
      type: "section",
      text: {
        type: "mrkdwn",
        text: `*Question:*\n${payload.question}`,
      },
    },
    {
      type: "section",
      text: {
        type: "mrkdwn",
        text: `*${payload.isPlugin ? "Refined" : "Raw Context"} Response:*\n${
          payload.answer
        }`,
      },
    },
  ];

  // Add context if available
  if (payload.metadata?.repository) {
    blocks.push({
      type: "context",
      elements: [
        {
          type: "mrkdwn",
          text: `*Repository:* ${payload.metadata.repository}${
            payload.metadata.filePath
              ? `\n*File:* ${payload.metadata.filePath}`
              : ""
          }${
            payload.metadata.lineNumbers
              ? `\n*Lines:* ${payload.metadata.lineNumbers.start}-${payload.metadata.lineNumbers.end}`
              : ""
          }`,
        },
      ],
    });
  }

  const response = await fetch("/api/slack", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ blocks }),
  });

  if (!response.ok) {
    throw new Error("Failed to share to Slack");
  }

  return response;
}
