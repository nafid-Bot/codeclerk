"use client"

import { useEffect, useState } from 'react';
import { Repository } from '@/types/github';
import { fetchOrganizationRepos } from '@/utils/github';
import { formatDistanceToNow } from 'date-fns';
import SearchBar from './SearchBar';

export default function RepositoryList() {
  const [repositories, setRepositories] = useState<Repository[]>([]);
  const [filteredRepos, setFilteredRepos] = useState<Repository[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    async function loadRepos() {
      try {
        const repos = await fetchOrganizationRepos();
        setRepositories(repos);
        setFilteredRepos(repos);
      } catch (error) {
        setError('Failed to load repositories');
        console.error(error);
      } finally {
        setLoading(false);
      }
    }
    loadRepos();
  }, []);

  const handleSearch = (term: string) => {
    if (!term) {
      setFilteredRepos(repositories);
      return;
    }

    const filtered = repositories.filter(repo => 
      repo.name.toLowerCase().includes(term) || 
      (repo.description?.toLowerCase().includes(term))
    );
    setFilteredRepos(filtered);
  };

  useEffect(() => {
    const handleSearchEvent = (e: CustomEvent<string>) => {
      handleSearch(e.detail);
    };

    window.addEventListener('repository-search', handleSearchEvent as EventListener);
    return () => {
      window.removeEventListener('repository-search', handleSearchEvent as EventListener);
    };
  }, [handleSearch]);

  if (loading) {
    return <div className="animate-pulse space-y-4">
      {[...Array(3)].map((_, i) => (
        <div key={i} className="h-32 bg-gray-100 dark:bg-gray-800 rounded-lg"/>
      ))}
    </div>;
  }

  if (error) {
    return <div className="text-red-500">{error}</div>;
  }

  return (
    <>
      <SearchBar onSearch={handleSearch} />
      <div className="grid gap-4 mt-4">
        {filteredRepos.map((repo) => (
          <div
            key={repo.id}
            className="p-4 rounded-lg border border-gray-200 dark:border-gray-800 hover:border-blue-500 transition-colors"
          >
            <div className="flex items-center justify-between mb-2">
              <h3 className="font-semibold text-lg">{repo.name}</h3>
              <div className="flex items-center gap-2">
                <span className="text-sm text-gray-500">
                  {formatDistanceToNow(new Date(repo.updated_at), { addSuffix: true })}
                </span>
                <span className="text-xs px-2 py-1 rounded-full bg-gray-100 dark:bg-gray-800">
                  {repo.visibility}
                </span>
              </div>
            </div>
            <p className="text-gray-600 dark:text-gray-400 mb-3">
              {repo.description || 'No description provided'}
            </p>
            <div className="flex items-center gap-4">
              {repo.language && (
                <span className="text-sm bg-gray-100 dark:bg-gray-800 px-2 py-1 rounded">
                  {repo.language}
                </span>
              )}
              <a
                href={repo.html_url}
                target="_blank"
                rel="noopener noreferrer"
                className="text-sm text-blue-500 hover:underline"
              >
                Go to repo
              </a>
            </div>
          </div>
        ))}
      </div>
    </>
  );
} 