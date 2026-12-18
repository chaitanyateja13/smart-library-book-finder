import React, { useState, useEffect } from 'react';
import { useSearchParams, Link, useNavigate } from 'react-router-dom';
import axios from 'axios';
import { Search, Filter, Grid, List, BookCard } from 'lucide-react';

interface Book {
  id: number;
  title: string;
  description: string;
  isbn: string | null;
  publisher: string | null;
  publication_year: number | null;
  is_sample: boolean;
  availability: string;
  categories: { name: string }[];
  authors: { name: string }[];
  location: {
    building: string;
    floor: string;
    section: string;
    rack: string | null;
    shelf: string | null;
  } | null;
}

const Explore: React.FC = () => {
  const [searchParams] = useSearchParams();
  const navigate = useNavigate();
  const [books, setBooks] = useState<Book[]>([]);
  const [loading, setLoading] = useState(true);
  const [viewMode, setViewMode] = useState<'grid' | 'list'>('grid');
  const [filterAvailability, setFilterAvailability] = useState<'All' | 'Available' | 'Issued'>('All');
  const [searchQuery, setSearchQuery] = useState(searchParams.get('q') || '');

  // Fetch books
  useEffect(() => {
    const fetchBooks = async () => {
      setLoading(true);
      try {
        const params: any = {};
        if (searchParams.get('q')) params.q = searchParams.get('q');
        if (filterAvailability !== 'All') params.availability = filterAvailability;

        const response = await axios.get('/api/books', { params });
        setBooks(response.data);
      } catch (error) {
        console.error('Error fetching books:', error);
      } finally {
        setLoading(false);
      }
    };
    fetchBooks();
  }, [searchParams, filterAvailability]);

  const handleSearch = (e: React.FormEvent) => {
    e.preventDefault();
    navigate(`/explore?q=${encodeURIComponent(searchQuery)}`);
  };

  const BookGridCard: React.FC<{ book: Book }> = ({ book }) => (
    <Link to={`/books/${book.id}`} className="group">
      <div className="bg-ivory rounded-xl border border-champagne/20 p-6 hover:shadow-luxury transition-all">
        <div className="flex justify-between items-start mb-4">
          <span className="text-xs font-medium text-dusty bg-champagne/10 px-2 py-1 rounded-full">
            {book.is_sample ? 'Sample' : 'Catalog'}
          </span>
          <span className="text-xs px-2 py-1 rounded-full text-champagne bg-navy/10">
            {book.availability}
          </span>
        </div>
        <h3 className="font-heading text-lg text-navy group-hover:text-lavender transition">
          {book.title}
        </h3>
        <p className="text-sm text-dusty mt-2 line-clamp-2">
          {book.description}
        </p>
        <div className="mt-4 flex flex-wrap gap-2">
          {book.categories.slice(0, 2).map(cat => (
            <span key={cat.name} className="text-xs text-dusty bg-ivory/50 px-2 py-1 rounded">
              {cat.name}
            </span>
          ))}
        </div>
        <div className="mt-4 text-xs text-gray-500">
          by {book.authors.map(a => a.name).join(', ')}
        </div>
        {book.location && (
          <div className="mt-2 text-xs text-gray-500">
            📍 {book.location.building}, {book.location.section}
          </div>
        )}
      </div>
    </Link>
  );

  const BookListRow: React.FC<{ book: Book }> = ({ book }) => (
    <Link to={`/books/${book.id}`} className="group">
      <div className="bg-ivory rounded-xl border border-champagne/20 p-4 hover:shadow-luxury transition-all flex">
        <div className="flex-1">
          <div className="flex justify-between items-start">
            <h3 className="font-heading text-base text-navy group-hover:text-lavender transition">
              {book.title}
            </h3>
            <span className="text-xs px-2 py-1 rounded-full text-champagne bg-navy/10">
              {book.availability}
            </span>
          </div>
          <p className="text-sm text-dusty mt-1 line-clamp-2">
            {book.description}
          </p>
          <div className="flex flex-wrap gap-2 mt-2">
            {book.authors.map(a => (
              <span key={a.name} className="text-xs text-gray-600">{a.name}</span>
            ))}
            {book.categories.slice(0, 2).map(cat => (
              <span key={cat.name} className="text-xs text-dusty bg-ivory/50 px-2 py-1 rounded">
                {cat.name}
              </span>
            ))}
          </div>
        </div>
        {book.location && (
          <div className="text-xs text-dusty whitespace-nowrap ml-4">
            <div className="font-medium mb-1">Location</div>
            <div>{book.location.building}</div>
            <div>{book.location.section} • Shelf {book.location.shelf}</div>
          </div>
        )}
      </div>
    </Link>
  );

  if (loading) {
    return (
      <div className="min-h-screen bg-ivory text-ink">
        <div className="max-w-7xl mx-auto px-4 py-8">
          <h1 className="text-3xl font-heading text-navy mb-8">Explore Books</h1>
          <div className="grid md:grid-cols-3 gap-6">
            {[...Array(6)].map((_, i) => (
              <div key={i} className="h-64 bg-champagne/10 rounded-xl animate-pulse" />
            ))}
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-ivory text-ink">
      <div className="max-w-7xl mx-auto px-4 py-8">
        <h1 className="text-3xl font-heading text-navy mb-8">Explore Books</h1>

        {/* Search and Filters */}
        <div className="flex flex-col md:flex-row gap-4 mb-6">
          <form onSubmit={handleSearch} className="flex-1">
            <div className="relative">
              <Search className="absolute left-4 top-1/2 -translate-y-1/2 w-5 h-5 text-dusty" />
              <input
                type="text"
                placeholder="Search books..."
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                className="w-full pl-12 pr-4 py-3 rounded-xl border border-champagne/30 focus:outline-none focus:ring-2 focus:ring-champagne/50 bg-ivory"
              />
            </div>
          </form>

          <div className="flex gap-3">
            <select
              value={filterAvailability}
              onChange={(e) => setFilterAvailability(e.target.value as any)}
              className="px-4 py-3 rounded-xl border border-champagne/30 bg-ivory focus:outline-none focus:ring-2 focus:ring-champagne/50"
            >
              <option value="All">All Available</option>
              <option value="Available">Available Only</option>
              <option value="Issued">Issued</option>
            </select>

            <button
              onClick={() => setViewMode(viewMode === 'grid' ? 'list' : 'grid')}
              className="px-4 py-3 rounded-xl border border-champagne/30 bg-ivory hover:bg-champagne/10 transition flex items-center gap-2"
            >
              {viewMode === 'grid' ? <List className="w-4 h-4" /> : <Grid className="w-4 h-4" />}
              {viewMode === 'grid' ? 'List' : 'Grid'}
            </button>
          </div>
        </div>

        {/* Results */}
        <div className="mb-4 text-sm text-dusty">
          {books.length} book{ books.length !== 1 ? 's' : ''} found
        </div>

        {books.length === 0 ? (
          <div className="text-center py-20">
            <BookCard className="w-24 h-24 mx-auto text-champagne/20" />
            <h3 className="font-heading text-xl mb-2 text-navy">No books found</h3>
            <p className="text-dusty">Try adjusting your search or filters.</p>
          </div>
        ) : (
          <div className={viewMode === 'grid' ? 'grid md:grid-cols-2 lg:grid-cols-3 gap-6' : 'flex flex-col gap-4'}>
            {books.map(book =>
              viewMode === 'grid' ?
                <BookGridCard key={book.id} book={book} /> :
                <BookListRow key={book.id} book={book} />
            )}
          </div>
        )}
      </div>

      {/* Sample records badge */}
      <footer className="py-4 text-center text-sm text-dusty/70">
        <span className="px-2 py-1 bg-champagne/10 rounded-full text-xs">Sample record</span>
      </footer>
    </div>
  );
};

export default Explore;