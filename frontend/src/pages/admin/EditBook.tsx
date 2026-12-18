import React, { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import axios from 'axios';
import { Save, X, MapPin, Tag, User, FileText } from 'lucide-react';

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

const EditBook: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();

  const [book, setBook] = useState<Book | null>(null);
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);

  useEffect(() => {
    const fetchBook = async () => {
      setLoading(true);
      try {
        const response = await axios.get(`/api/books/${id}`);
        setBook(response.data);
      } catch (error) {
        console.error('Error fetching book:', error);
        navigate('/admin/dashboard');
      } finally {
        setLoading(false);
      }
    };
    fetchBook();
  }, [id, navigate]);

  const handleUpdate = async () => {
    if (!book) return;

    setSaving(true);
    try {
      await axios.put(`/api/books/${id}`, book);
      navigate('/admin/dashboard');
    } catch (error) {
      console.error('Error updating book:', error);
    } finally {
      setSaving(false);
    }
  };

  const handleDelete = async () => {
    if (!window.confirm('Are you sure you want to delete this book? This cannot be undone.')) return;

    try {
      await axios.delete(`/api/books/${id}`);
      navigate('/admin/dashboard');
    } catch (error) {
      console.error('Error deleting book:', error);
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-ivory text-ink">
        <div className="max-w-4xl mx-auto px-4 py-8">
          <div className="text-center py-20">
            <div className="w-8 h-8 border-2 border-champagne/30 border-t-champagne rounded-full animate-spin mx-auto mb-4" />
            <p className="text-dusty">Loading book...</p>
          </div>
        </div>
      </div>
    );
  }

  if (!book) {
    return (
      <div className="min-h-screen bg-ivory text-ink">
        <div className="max-w-4xl mx-auto px-4 py-8">
          <p className="text-dusty">Book not found.</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-ivory text-ink">
      <div className="max-w-4xl mx-auto px-4 py-8">
        <div className="flex justify-between items-center mb-6">
          <h1 className="text-3xl font-heading text-navy">Edit Book</h1>
          <button
            onClick={() => navigate('/admin/dashboard')}
            className="px-4 py-2 rounded-xl border border-champagne/30 hover:bg-champagne/10 transition"
          >
            <X className="w-4 h-4" /> Cancel
          </button>
        </div>

        <form onSubmit={(e) => { e.preventDefault(); handleUpdate(); }} className="bg-ivory rounded-xl border border-champagne/20 p-6 shadow-luxury">
          {/* Title */}
          <div className="mb-6">
            <label className="text-sm font-medium text-navy mb-2 block">Title *</label>
            <input
              type="text"
              value={book.title}
              onChange={e => setBook({ ...book, title: e.target.value })}
              className="w-full px-4 py-3 rounded-xl border border-champagne/30 focus:outline-none focus:ring-2 focus:ring-champagne/50 bg-ivory"
              required
            />
          </div>

          {/* Authors */}
          <div className="mb-6">
            <label className="text-sm font-medium text-navy mb-2 flex items-center gap-2">
              <User className="w-4 h-4" />
              Authors
            </label>
            <div className="flex flex-wrap gap-2 mb-3">
              {book.authors.map((a, i) => (
                <span key={i} className="flex items-center gap-1 px-3 py-1 bg-champagne/10 text-navy text-sm rounded-full">
                  {a.name}
                  <button
                    type="button"
                    onClick={() => {
                      const newAuthors = [...book.authors];
                      newAuthors.splice(i, 1);
                      setBook({ ...book, authors: newAuthors });
                    }}
                    className="hover:bg-champagne/20 rounded-full w-5 h-5 flex items-center justify-center"
                  >
                    <X className="w-3 h-3" />
                  </button>
                </span>
              ))}
            </div>
            <input
              type="text"
              placeholder="Add author (comma-separated)"
              className="w-full px-4 py-2 rounded-xl border border-champagne/30 bg-ivory"
              onKeyDown={(e) => {
                if (e.key === 'Enter' && e.currentTarget.value) {
                  const names = e.currentTarget.value.split(',').map(n => n.trim()).filter(n => n);
                  setBook({
                    ...book,
                    authors: [...book.authors, ...names.map(n => ({ name: n }))]
                  });
                  e.currentTarget.value = '';
                }
              }}
            />
          </div>

          {/* Categories */}
          <div className="mb-6">
            <label className="text-sm font-medium text-navy mb-2 flex items-center gap-2">
              <Tag className="w-4 h-4" />
              Categories
            </label>
            <div className="flex flex-wrap gap-2 mb-3">
              {book.categories.map((c, i) => (
                <span key={i} className="px-3 py-1 bg-navy/10 text-navy text-sm rounded-full">
                  {c.name}
                </span>
              ))}
            </div>
            <input
              type="text"
              placeholder="Add category (comma-separated)"
              className="w-full px-4 py-2 rounded-xl border border-champagne/30 bg-ivory"
              onKeyDown={(e) => {
                if (e.key === 'Enter' && e.currentTarget.value) {
                  const names = e.currentTarget.value.split(',').map(n => n.trim()).filter(n => n);
                  const existing = new Set(book.categories.map(c => c.name));
                  const newCats = names.filter(n => !existing.has(n));
                  if (newCats.length) {
                    setBook({
                      ...book,
                      categories: [...book.categories, ...newCats.map(n => ({ name: n }))]
                    });
                  }
                  e.currentTarget.value = '';
                }
              }}
            />
          </div>

          {/* Description */}
          <div className="mb-6">
            <label className="text-sm font-medium text-navy mb-2 flex items-center gap-2">
              <FileText className="w-4 h-4" />
              Description
            </label>
            <textarea
              value={book.description || ''}
              onChange={e => setBook({ ...book, description: e.target.value })}
              className="w-full px-4 py-3 rounded-xl border border-champagne/30 focus:outline-none focus:ring-2 focus:ring-champagne/50 bg-ivory min-h-[100px]"
            />
          </div>

          {/* Availability */}
          <div className="mb-6">
            <label className="text-sm font-medium text-navy mb-2 block">Availability</label>
            <select
              value={book.availability}
              onChange={e => setBook({ ...book, availability: e.target.value })}
              className="w-full px-4 py-2 rounded-xl border border-champagne/30 focus:outline-none focus:ring-2 focus:ring-champagne/50 bg-ivory"
            >
              <option value="Available">Available</option>
              <option value="Issued">Issued</option>
              <option value="Unavailable">Unavailable</option>
            </select>
          </div>

          {/* Location */}
          <div className="mb-6">
            <label className="text-sm font-medium text-navy mb-2 flex items-center gap-2">
              <MapPin className="w-4 h-4" />
              Physical Location
            </label>
            <div className="grid md:grid-cols-2 gap-4">
              <input
                type="text"
                value={book.location?.building || ''}
                onChange={e => setBook({
                  ...book,
                  location: {
                    ...book.location,
                    building: e.target.value,
                    floor: book.location?.floor || '',
                    section: book.location?.section || '',
                    rack: book.location?.rack || '',
                    shelf: book.location?.shelf || ''
                  }
                })}
                className="px-4 py-2 rounded-xl border border-champagne/30 focus:outline-none focus:ring-2 focus:ring-champagne/50 bg-ivory"
                placeholder="Building"
              />
              <input
                type="text"
                value={book.location?.floor || ''}
                onChange={e => setBook({
                  ...book,
                  location: {
                    ...book.location,
                    floor: e.target.value,
                    building: book.location?.building || '',
                    section: book.location?.section || '',
                    rack: book.location?.rack || '',
                    shelf: book.location?.shelf || ''
                  }
                })}
                className="px-4 py-2 rounded-xl border border-champagne/30 focus:outline-none focus:ring-2 focus:ring-champagne/50 bg-ivory"
                placeholder="Floor"
              />
              <input
                type="text"
                value={book.location?.section || ''}
                onChange={e => setBook({
                  ...book,
                  location: {
                    ...book.location,
                    section: e.target.value,
                    building: book.location?.building || '',
                    floor: book.location?.floor || '',
                    rack: book.location?.rack || '',
                    shelf: book.location?.shelf || ''
                  }
                })}
                className="px-4 py-2 rounded-xl border border-champagne/30 focus:outline-none focus:ring-2 focus:ring-champagne/50 bg-ivory"
                placeholder="Section"
              />
              <input
                type="text"
                value={book.location?.rack || ''}
                onChange={e => setBook({
                  ...book,
                  location: {
                    ...book.location,
                    rack: e.target.value,
                    building: book.location?.building || '',
                    floor: book.location?.floor || '',
                    section: book.location?.section || '',
                    shelf: book.location?.shelf || ''
                  }
                })}
                className="px-4 py-2 rounded-xl border border-champagne/30 focus:outline-none focus:ring-2 focus:ring-champagne/50 bg-ivory"
                placeholder="Rack"
              />
              <input
                type="text"
                value={book.location?.shelf || ''}
                onChange={e => setBook({
                  ...book,
                  location: {
                    ...book.location,
                    shelf: e.target.value,
                    building: book.location?.building || '',
                    floor: book.location?.floor || '',
                    section: book.location?.section || '',
                    rack: book.location?.rack || ''
                  }
                })}
                className="px-4 py-2 rounded-xl border border-champagne/30 focus:outline-none focus:ring-2 focus:ring-champagne/50 bg-ivory md:col-span-2"
                placeholder="Shelf"
              />
            </div>
          </div>

          {/* Submit */}
          <div className="flex gap-3 justify-end">
            <button
              type="button"
              onClick={() => navigate('/admin/dashboard')}
              className="px-4 py-2 rounded-xl border border-champagne/30 text-dusty hover:bg-champagne/10 transition"
            >
              Cancel
            </button>
            <button
              type="button"
              onClick={handleDelete}
              className="px-4 py-2 rounded-xl border border-red-200 text-red-600 hover:bg-red-50 transition"
            >
              Delete Book
            </button>
            <button
              type="submit"
              disabled={saving}
              className="px-4 py-2 bg-navy text-ivory rounded-xl font-medium hover:opacity-90 transition disabled:opacity-50 flex items-center gap-2"
            >
              {saving ? (
                <>
                  <div className="w-4 h-4 border-2 border-ivory/30 border-t-ivory rounded-full animate-spin" />
                  Saving...
                </>
              ) : (
                <>
                  <Save className="w-4 h-4" />
                  Save Changes
                </>
              )}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
};

export default EditBook;