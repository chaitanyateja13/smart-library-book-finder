import React, { useState, useEffect } from 'react';
import { useParams, Link, useNavigate } from 'react-router-dom';
import axios from 'axios';
import { MapPin, Calendar, BookOpen, Tag, User, FileText } from 'lucide-react';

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
  created_at: string | null;
  updated_at: string | null;
  location: {
    building: string;
    floor: string;
    section: string;
    rack: string | null;
    shelf: string | null;
  } | null;
}

const BookDetails: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const [book, setBook] = useState<Book | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchBook = async () => {
      setLoading(true);
      try {
        const response = await axios.get(`/api/books/${id}`);
        setBook(response.data);
      } catch (error) {
        console.error('Error fetching book:', error);
        navigate('/explore');
      } finally {
        setLoading(false);
      }
    };
    fetchBook();
  }, [id, navigate]);

  if (loading) {
    return (
      <div className="min-h-screen bg-ivory text-ink">
        <div className="max-w-4xl mx-auto px-4 py-8">
          <div className="h-8 bg-champagne/20 rounded-xl mb-6 animate-pulse" />
          <div className="h-64 bg-champagne/10 rounded-xl mb-6 animate-pulse" />
          <div className="space-y-3 mb-8">
            {[...Array(4)].map((_, i) => (
              <div key={i} className="h-4 bg-champagne/20 rounded animate-pulse" />
            ))}
          </div>
        </div>
      </div>
    );
  }

  if (!book) {
    return (
      <div className="min-h-screen bg-ivory text-ink">
        <div className="max-w-4xl mx-auto px-4 py-8">
          <h1 className="text-3xl font-heading text-navy mb-4">Book Not Found</h1>
          <Link to="/explore" className="text-navy hover:underline">Go back to explore</Link>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-ivory text-ink">
      <div className="max-w-4xl mx-auto px-4 py-8">
        {/* Back button */}
        <Link to="/explore" className="inline-flex items-center gap-2 text-dusty hover:text-navy transition mb-6">
          ← Back to Explore
        </Link>

        <div className="grid lg:grid-cols-2 gap-8">
          {/* Book Info */}
          <div>
            <h1 className="text-3xl font-heading text-navy mb-4">{book.title}</h1>

            <div className="mb-6">
              <span className={`px-3 py-1 rounded-full text-xs font-medium ${
                book.is_sample
                  ? 'bg-champagne/10 text-champagne'
                  : 'bg-navy/10 text-navy'
              }`}>
                {book.is_sample ? 'Sample Record' : 'Catalog Record'}
              </span>
            </div>

            <div className="space-y-4 mb-6">
              <div className="flex items-center gap-3">
                <User className="w-5 h-5 text-dusty" />
                <span className="text-dusty">by {book.authors.map(a => a.name).join(', ')}</span>
              </div>

              {book.publisher && (
                <div className="flex items-center gap-3">
                  <BookOpen className="w-5 h-5 text-dusty" />
                  <span className="text-dusty">{book.publisher}</span>
                </div>
              )}

              {book.publication_year && (
                <div className="flex items-center gap-3">
                  <Calendar className="w-5 h-5 text-dusty" />
                  <span className="text-dusty">{book.publication_year}</span>
                </div>
              )}

              {book.categories.length > 0 && (
                <div className="flex items-center gap-3">
                  <Tag className="w-5 h-5 text-dusty" />
                  <span className="text-dusty">{book.categories.map(c => c.name).join(', ')}</span>
                </div>
              )}

              {book.isbn && (
                <div className="flex items-center gap-3">
                  <FileText className="w-5 h-5 text-dusty" />
                  <span className="text-dusty">ISBN: {book.isbn}</span>
                </div>
              )}
            </div>

            <div className="mb-6">
              <h2 className="font-heading text-lg text-navy mb-2">Availability</h2>
              <span className={`px-3 py-1 rounded-full text-xs font-medium ${
                book.availability === 'Available'
                  ? 'bg-green-50 text-green-700'
                  : book.availability === 'Issued'
                    ? 'bg-orange-50 text-orange-700'
                    : 'bg-gray-50 text-gray-700'
              }`}>
                {book.availability}
              </span>
            </div>

            {book.description && (
              <div>
                <h2 className="font-heading text-lg text-navy mb-2">Description</h2>
                <p className="text-dusty leading-relaxed">{book.description}</p>
              </div>
            )}
          </div>

          {/* Physical Location Card */}
          {book.location && (
            <div className="lg:sticky top-24">
              <div className="bg-ivory rounded-xl border border-champagne/20 p-6 shadow-luxury">
                <h3 className="font-heading text-lg text-navy mb-4 flex items-center gap-2">
                  <MapPin className="w-5 h-5 text-navy" />
                  Find it on the Shelf
                </h3>

                <div className="space-y-3">
                  {[
                    { label: 'Building', value: book.location.building },
                    { label: 'Floor', value: book.location.floor },
                    { label: 'Section', value: book.location.section },
                    { label: 'Rack', value: book.location.rack || 'N/A' },
                    { label: 'Shelf', value: book.location.shelf || 'N/A' }
                  ].map((item) => (
                    <div key={item.label} className="flex justify-between py-2 border-b border-champagne/10 last:border-b-0">
                      <span className="text-sm text-dusty">{item.label}:</span>
                      <span className="text-sm font-medium text-ink">{item.value}</span>
                    </div>
                  ))}
                </div>

                <div className="mt-6 p-4 bg-champagne/5 rounded-xl">
                  <p className="text-xs text-dusty mb-2">Shelf location card</p>
                  <div className="font-mono text-sm text-navy">
                    <span className="text-champagne">┌─┐</span>
                    <span className="ml-2">Building: {book.location.building}</span>
                  </div>
                  <div className="font-mono text-sm text-navy mt-1">
                    <span className="text-champagne">├─┤</span>
                    <span className="ml-2">Floor: {book.location.floor}</span>
                  </div>
                  <div className="font-mono text-sm text-navy mt-1">
                    <span className="text-champagne">├─┤</span>
                    <span className="ml-2">Section: {book.location.section}</span>
                  </div>
                  {book.location.rack && (
                    <div className="font-mono text-sm text-navy mt-1">
                      <span className="text-champagne">├─┤</span>
                      <span className="ml-2">Rack: {book.location.rack}</span>
                    </div>
                  )}
                  <div className="font-mono text-sm text-navy mt-1">
                    <span className="text-champagne">└─┘</span>
                    <span className="ml-2">Shelf: {book.location.shelf || 'N/A'}</span>
                  </div>
                </div>
              </div>
            </div>
          )}
        </div>
      </div>

      {/* Sample records badge */}
      <footer className="py-4 text-center text-sm text-dusty/70">
        <span className="px-2 py-1 bg-champagne/10 rounded-full text-xs">Sample record</span>
      </footer>
    </div>
  );
};

export default BookDetails;