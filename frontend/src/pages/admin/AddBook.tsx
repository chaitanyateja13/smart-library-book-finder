import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import axios from 'axios';
import { Save, X, MapPin, Tag, User, FileText, Calendar, Award } from 'lucide-react';

interface LocationForm {
  building: string;
  floor: string;
  section: string;
  rack: string;
  shelf: string;
}

const AddBook: React.FC = () => {
  const navigate = useNavigate();

  const [formData, setFormData] = useState({
    title: '',
    authors: [''],
    description: '',
    categories: [''],
    isbn: '',
    publisher: '',
    publication_year: '',
    is_sample: true,
    availability: 'Available' as const,
    location: {
      building: '',
      floor: '',
      section: '',
      rack: '',
      shelf: ''
    }
  });

  const [saving, setSaving] = useState(false);

  const updateField = (field: string, value: any) => {
    setFormData(prev => ({ ...prev, [field]: value }));
  };

  const updateLocation = (field: string, value: string) => {
    setFormData(prev => ({
      ...prev,
      location: { ...prev.location, [field]: value }
    }));
  };

  const addArrayItem = (field: string) => {
    setFormData(prev => ({
      ...prev,
      [field]: [...prev[field as keyof typeof formData] as string[], '']
    }));
  };

  const removeArrayItem = (field: string, index: number) => {
    setFormData(prev => ({
      ...prev,
      [field]: (prev[field as keyof typeof formData] as string[]).filter((_, i) => i !== index)
    }));
  };

  const updateArrayItem = (field: string, index: number, value: string) => {
    setFormData(prev => ({
      ...prev,
      [field]: (prev[field as keyof typeof formData] as string[]).map((item, i) =>
        i === index ? value : item
      )
    }));
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setSaving(true);

    try {
      const submitData = {
        ...formData,
        authors: formData.authors.filter(a => a.trim()),
        categories: formData.categories.filter(c => c.trim()),
        location: formData.location.building ? formData.location : undefined
      };

      await axios.post('/api/books', submitData);
      navigate('/admin/dashboard');
    } catch (error) {
      console.error('Error saving book:', error);
    } finally {
      setSaving(false);
    }
  };

  return (
    <div className="min-h-screen bg-ivory text-ink">
      <div className="max-w-4xl mx-auto px-4 py-8">
        <div className="flex justify-between items-center mb-6">
          <h1 className="text-3xl font-heading text-navy">Add New Book</h1>
          <button
            onClick={() => navigate('/admin/dashboard')}
            className="px-4 py-2 rounded-xl border border-champagne/30 hover:bg-champagne/10 transition"
          >
            <X className="w-4 h-4" /> Cancel
          </button>
        </div>

        <form onSubmit={handleSubmit} className="bg-ivory rounded-xl border border-champagne/20 p-6 shadow-luxury">
          {/* Title */}
          <div className="mb-6">
            <label className="text-sm font-medium text-navy mb-2 block">Title *</label>
            <input
              type="text"
              value={formData.title}
              onChange={e => updateField('title', e.target.value)}
              className="w-full px-4 py-3 rounded-xl border border-champagne/30 focus:outline-none focus:ring-2 focus:ring-champagne/50 bg-ivory"
              placeholder="Book title"
              required
            />
          </div>

          {/* Authors */}
          <div className="mb-6">
            <label className="text-sm font-medium text-navy mb-2 flex items-center gap-2">
              <User className="w-4 h-4" />
              Authors
            </label>
            {formData.authors.map((author, i) => (
              <div key={i} className="flex gap-2 mb-2">
                <input
                  type="text"
                  value={author}
                  onChange={e => updateArrayItem('authors', i, e.target.value)}
                  className="flex-1 px-4 py-2 rounded-xl border border-champagne/30 focus:outline-none focus:ring-2 focus:ring-champagne/50 bg-ivory"
                  placeholder="Author name"
                />
                {formData.authors.length > 1 && (
                  <button
                    type="button"
                    onClick={() => removeArrayItem('authors', i)}
                    className="px-3 rounded-xl border border-red-200 text-red-600 hover:bg-red-50"
                  >
                    <X className="w-4 h-4" />
                  </button>
                )}
              </div>
            ))}
            <button
              type="button"
              onClick={() => addArrayItem('authors')}
              className="text-sm text-navy hover:underline"
            >
              + Add another author
            </button>
          </div>

          {/* Description */}
          <div className="mb-6">
            <label className="text-sm font-medium text-navy mb-2 flex items-center gap-2">
              <FileText className="w-4 h-4" />
              Description
            </label>
            <textarea
              value={formData.description}
              onChange={e => updateField('description', e.target.value)}
              className="w-full px-4 py-3 rounded-xl border border-champagne/30 focus:outline-none focus:ring-2 focus:ring-champagne/50 bg-ivory min-h-[100px]"
              placeholder="Book description..."
            />
          </div>

          {/* Categories */}
          <div className="mb-6">
            <label className="text-sm font-medium text-navy mb-2 flex items-center gap-2">
              <Tag className="w-4 h-4" />
              Categories
            </label>
            {formData.categories.filter(c => c.trim()).length > 0 && (
              <div className="flex flex-wrap gap-2 mb-3">
                {formData.categories.filter(c => c.trim()).map((cat, i) => (
                  <span key={i} className="px-3 py-1 bg-champagne/10 text-navy text-sm rounded-full">
                    {cat}
                  </span>
                ))}
              </div>
            )}
            {formData.categories.map((cat, i) => (
              <div key={i} className="flex gap-2 mb-2">
                <input
                  type="text"
                  value={cat}
                  onChange={e => updateArrayItem('categories', i, e.target.value)}
                  className="flex-1 px-4 py-2 rounded-xl border border-champagne/30 focus:outline-none focus:ring-2 focus:ring-champagne/50 bg-ivory"
                  placeholder="Category name"
                />
              </div>
            ))}
            <button
              type="button"
              onClick={() => addArrayItem('categories')}
              className="text-sm text-navy hover:underline"
            >
              + Add category
            </button>
          </div>

          {/* Publisher and Year */}
          <div className="grid md:grid-cols-2 gap-4 mb-6">
            <div>
              <label className="text-sm font-medium text-navy mb-2 block">Publisher</label>
              <input
                type="text"
                value={formData.publisher}
                onChange={e => updateField('publisher', e.target.value)}
                className="w-full px-4 py-2 rounded-xl border border-champagne/30 focus:outline-none focus:ring-2 focus:ring-champagne/50 bg-ivory"
                placeholder="Publisher"
              />
            </div>
            <div>
              <label className="text-sm font-medium text-navy mb-2 block">Year</label>
              <input
                type="number"
                value={formData.publication_year}
                onChange={e => updateField('publication_year', e.target.value)}
                className="w-full px-4 py-2 rounded-xl border border-champagne/30 focus:outline-none focus:ring-2 focus:ring-champagne/50 bg-ivory"
                placeholder="Publication year"
              />
            </div>
          </div>

          {/* ISBN */}
          <div className="mb-6">
            <label className="text-sm font-medium text-navy mb-2 block">ISBN</label>
            <input
              type="text"
              value={formData.isbn}
              onChange={e => updateField('isbn', e.target.value)}
              className="w-full px-4 py-2 rounded-xl border border-champagne/30 focus:outline-none focus:ring-2 focus:ring-champagne/50 bg-ivory"
              placeholder="ISBN (optional)"
            />
          </div>

          {/* Availability */}
          <div className="mb-6">
            <label className="text-sm font-medium text-navy mb-2 block">Availability</label>
            <select
              value={formData.availability}
              onChange={e => updateField('availability', e.target.value)}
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
                value={formData.location.building}
                onChange={e => updateLocation('building', e.target.value)}
                className="px-4 py-2 rounded-xl border border-champagne/30 focus:outline-none focus:ring-2 focus:ring-champagne/50 bg-ivory"
                placeholder="Building"
                required
              />
              <input
                type="text"
                value={formData.location.floor}
                onChange={e => updateLocation('floor', e.target.value)}
                className="px-4 py-2 rounded-xl border border-champagne/30 focus:outline-none focus:ring-2 focus:ring-champagne/50 bg-ivory"
                placeholder="Floor"
                required
              />
              <input
                type="text"
                value={formData.location.section}
                onChange={e => updateLocation('section', e.target.value)}
                className="px-4 py-2 rounded-xl border border-champagne/30 focus:outline-none focus:ring-2 focus:ring-champagne/50 bg-ivory"
                placeholder="Section"
                required
              />
              <input
                type="text"
                value={formData.location.rack}
                onChange={e => updateLocation('rack', e.target.value)}
                className="px-4 py-2 rounded-xl border border-champagne/30 focus:outline-none focus:ring-2 focus:ring-champagne/50 bg-ivory"
                placeholder="Rack"
              />
              <input
                type="text"
                value={formData.location.shelf}
                onChange={e => updateLocation('shelf', e.target.value)}
                className="px-4 py-2 rounded-xl border border-champagne/30 focus:outline-none focus:ring-2 focus:ring-champagne/50 bg-ivory md:col-span-2"
                placeholder="Shelf"
              />
            </div>
          </div>

          {/* Sample Book Toggle */}
          <div className="mb-6 p-4 bg-champagne/5 rounded-xl">
            <label className="flex items-center gap-3">
              <input
                type="checkbox"
                checked={formData.is_sample}
                onChange={e => updateField('is_sample', e.target.checked)}
                className="w-5 h-5 rounded border-champagne/30"
              />
              <span className="text-dusty">This is a sample book (for demonstration)</span>
            </label>
          </div>

          {/* Submit */}
          <button
            type="submit"
            disabled={saving}
            className="w-full py-3 bg-navy text-ivory rounded-xl font-medium hover:opacity-90 transition disabled:opacity-50 flex items-center justify-center gap-2"
          >
            {saving ? (
              <>
                <div className="w-4 h-4 border-2 border-ivory/30 border-t-ivory rounded-full animate-spin" />
                Saving...
              </>
            ) : (
              <>
                <Save className="w-4 h-4" />
                Save Book
              </>
            )}
          </button>
        </form>
      </div>
    </div>
  );
};

export default AddBook;