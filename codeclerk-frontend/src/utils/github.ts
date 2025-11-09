const GITHUB_API_URL = "https://api.github.com";

export async function fetchOrganizationRepos() {
  const response = await fetch(
    `${GITHUB_API_URL}/orgs/${process.env.GITHUB_ORG_NAME}/repos`,
    {
      headers: {
        Authorization: `token ${process.env.GITHUB_ACCESS_TOKEN}`,
        Accept: "application/vnd.github.v3+json",
      },
    }
  );

  if (!response.ok) {
    throw new Error("Failed to fetch repositories");
  }

  return response.json();
}
