import React, { useState, useEffect } from 'react';
import { useParams, Link } from 'react-router-dom';
import axios from 'axios';
import { BookOpen, Filter, Grid, List } from 'lucide-react';

interface Book {
  id: number;
  title: string;
  description: string;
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

const Category: React.FC = () => {
  const { name } = useParams<{ name: string }>();
  const [books, setBooks] = useState<Book[]>([]);
  const [loading, setLoading] = useState(true);
  const [viewMode, setViewMode] = useState<'grid' | 'list'>('grid');
  const [filterAvailability, setFilterAvailability] = useState<'All' | 'Available'>('All');

  useEffect(() => {
    const fetchCategoryBooks = async () => {
      setLoading(true);
      try {
        const params: any = {};
        if (filterAvailability !== 'All') params.availability = filterAvailability;

        const response = await axios.get(`/api/categories/${name}/books`, { params });
        setBooks(response.data);
      } catch (error) {
        console.error('Error fetching category books:', error);
      } finally {
        setLoading(false);
      }
    };
    fetchCategoryBooks();
  }, [name, filterAvailability]);

  const BookGridCard: React.FC<{ book: Book }> = ({ book }) => (
    <Link to={`/books/${book.id}`} className="group">
      <div className="bg-ivory rounded-xl border border-champagne/20 p-6 hover:shadow-luxury transition-all">
        <div className="flex justify-between items-start mb-4">
          <span className="text-xs font-medium text-dusty bg-champagne/10 px-2 py-1 rounded-full">
            {book.is_sample ? 'Sample' : 'Catalog'}
          </span>
          <span className={`text-xs px-2 py-1 rounded-full ${
            book.availability === 'Available'
              ? 'bg-green-50 text-green-700'
              : 'bg-orange-50 text-orange-700'
          }`}>
            {book.availability}
          </span>
        </div>
        <h3 className="font-heading text-lg text-navy group-hover:text-lavender transition">
          {book.title}
        </h3>
        <p className="text-sm text-dusty mt-2 line-clamp-2">
          {book.description}
        </p>
        <div className="mt-4 text-xs text-gray-600">
          by {book.authors.map(a => a.name).join(', ')}
        </div>
      </div>
    </Link>
  );

  if (loading) {
    return (
      <div className="min-h-screen bg-ivory text-ink">
        <div className="max-w-7xl mx-auto px-4 py-8">
          <div className="h-8 bg-champagne/20 rounded-xl mb-6 animate-pulse" />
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
        <div className="flex justify-between items-center mb-6">
          <h1 className="text-3xl font-heading text-navy">{name || 'Category'}</h1>

          <div className="flex gap-3">
            <select
              value={filterAvailability}
              onChange={(e) => setFilterAvailability(e.target.value as any)}
              className="px-4 py-2 rounded-xl border border-champagne/30 bg-ivory focus:outline-none focus:ring-2 focus:ring-champagne/50 text-sm"
            >
              <option value="All">All Available</option>
              <option value="Available">Available Only</option>
            </select>

            <button
              onClick={() => setViewMode(viewMode === 'grid' ? 'list' : 'grid')}
              className="px-4 py-2 rounded-xl border border-champagne/30 bg-ivory hover:bg-champagne/10 transition flex items-center gap-2"
            >
              {viewMode === 'grid' ? <List className="w-4 h-4" /> : <Grid className="w-4 h-4" />}
            </button>
          </div>
        </div>

        <div className="mb-4 text-sm text-dusty">
          {books.length} book{ books.length !== 1 ? 's' : ''} in {name}
        </div>

        {books.length === 0 ? (
          <div className="text-center py-20">
            <BookOpen className="w-24 h-24 mx-auto text-champagne/20 mb-4" />
            <h3 className="font-heading text-xl mb-2 text-navy">No books in this category</h3>
            <p className="text-dusty">Try browsing another category.</p>
          </div>
        ) : (
          <div className={viewMode === 'grid' ? 'grid md:grid-cols-2 lg:grid-cols-3 gap-6' : 'flex flex-col gap-4'}>
            {books.map(book =>
              viewMode === 'grid' ?
                <BookGridCard key={book.id} book={book} /> :
                <Link key={book.id} to={`/books/${book.id}`} className="bg-ivory rounded-xl border border-champagne/20 p-4 hover:shadow-luxury transition-all">
                  <div className="flex justify-between items-start">
                    <div>
                      <h3 className="font-heading text-base text-navy">{book.title}</h3>
                      <p className="text-sm text-dusty mt-1 line-clamp-2">{book.description}</p>
                      <div className="text-xs text-gray-600 mt-2">by {book.authors.map(a => a.name).join(', ')}</div>
                    </div>
                    <span className={`text-xs px-2 py-1 rounded-full ${
                      book.availability === 'Available'
                        ? 'bg-green-50 text-green-700'
                        : 'bg-orange-50 text-orange-700'
                    }`}>
                      {book.availability}
                    </span>
                  </div>
                </Link>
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

export default Category;