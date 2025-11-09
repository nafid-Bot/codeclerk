export interface Repository {
  id: number;
  name: string;
  description: string | null;
  language: string | null;
  updated_at: string;
  html_url: string;
  visibility: string;
}
