import Link from 'next/link';
import SearchBar from './SearchBar';

export default function Navbar() {
  const handleSearch = (term: string) => {
    // This will be handled by RepositoryList's context
    window.dispatchEvent(new CustomEvent('repository-search', { detail: term }));
  };

  return (
    <nav className="fixed top-0 w-full bg-background border-b border-gray-200 dark:border-gray-800">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex items-center justify-between h-16">
          <Link href="/" className="font-bold text-xl">
            Code Clerk
          </Link>
          <SearchBar onSearch={handleSearch} />
          <div className="flex items-center space-x-4">
            <div className="w-8 h-8 rounded-full bg-gray-300"></div>
          </div>
        </div>
      </div>
    </nav>
  );
} 