import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import axios from 'axios';
import { Search, BookOpen, GraduationCap, Brain, BarChart3 } from 'lucide-react';

interface Book {
  id: number;
  title: string;
  author: string;
  description: string;
  category: string;
  availability: string;
  is_sample: boolean;
}

const Home: React.FC = () => {
  const [searchQuery, setSearchQuery] = useState('');
  const navigate = useNavigate();

  const categories = [
    { name: 'Programming', slug: 'Programming', icon: '💻' },
    { name: 'Artificial Intelligence', slug: 'Artificial Intelligence', icon: '🤖' },
    { name: 'Mathematics', slug: 'Mathematics', icon: 'π' },
    { name: 'Data Science', slug: 'Data Science', icon: '📊' },
    { name: 'Business', slug: 'Business', icon: '💼' },
    { name: 'History', slug: 'History', icon: '📜' },
  ];

  const handleSearch = (e: React.FormEvent) => {
    e.preventDefault();
    if (searchQuery.trim()) {
      navigate(`/explore?q=${encodeURIComponent(searchQuery)}`);
    }
  };

  return (
    <div className="min-h-screen bg-ivory text-ink">
      {/* Header */}
      <header className="sticky top-0 z-50 bg-ivory/95 backdrop-blur-xs border-b border-champagne/20">
        <div className="max-w-7xl mx-auto px-4 py-4">
          <nav className="flex justify-between items-center">
            <Link to="/" className="text-2xl font-heading font-semibold text-navy">
              <span className="text-ink">Smart </span>
              <span className="text-navy">Library</span>
              <span className="text-navy">Finder</span>
            </Link>
            <div className="hidden md:flex gap-6">
              <Link to="/explore" className="text-sm font-medium hover:text-navy transition">Explore</Link>
              <Link to="/assistant" className="text-sm font-medium hover:text-navy transition">AI Assistant</Link>
              <Link to="/admin/login" className="text-sm font-medium hover:text-navy transition">Admin</Link>
            </div>
          </nav>
        </div>
      </header>

      {/* Hero Section */}
      <main className="relative">
        <section className="py-20 lg:py-32 bg-gradient-to-b from-ivory to-ivory-dark">
          <div className="max-w-4xl mx-auto px-4 text-center">
            {/* Decorative doodle */}
            <div className="mb-12 flex justify-center">
              <svg className="w-24 h-24 text-champagne/50" viewBox="0 0 100 100" fill="none">
                <path d="M20 60 Q40 20 60 40 Q80 20 100 40" stroke="currentColor" strokeWidth="2" fill="none" />
                <circle cx="50" cy="50" r="8" fill="currentColor" />
                <path d="M30 80 L35 75 L40 82" stroke="currentColor" strokeWidth="2" fill="none" />
              </svg>
            </div>

            <h1 className="text-5xl lg:text-6xl font-heading font-semibold mb-6">
              <span className="block mb-2">Find your perfect</span>
              <span className="text-navy block">read today.</span>
            </h1>

            <p className="text-lg text-dusty max-w-2xl mx-auto mb-12">
              Discover relevant books using natural language search. Our AI understands what you want to learn
              and finds the right books in the library.
            </p>

            {/* Search Bar */}
            <form onSubmit={handleSearch} className="max-w-2xl mx-auto">
              <div className="relative group">
                <Search className="absolute left-6 top-1/2 -translate-y-1/2 w-5 h-5 text-dusty transition group-focus-within:text-navy" />
                <input
                  type="text"
                  placeholder="What would you like to learn today?"
                  value={searchQuery}
                  onChange={(e) => setSearchQuery(e.target.value)}
                  className="w-full pl-14 pr-6 py-4 text-lg rounded-xl border-2 border-champagne/30 focus:outline-none focus:ring-2 focus:ring-champagne/50 focus:border-navy/30 bg-ivory shadow-luxury"
                />
                <button
                  type="submit"
                  className="absolute right-4 top-1/2 -translate-y-1/2 px-6 py-2 bg-navy text-ivory rounded-lg font-medium hover:bg-navy/90 transition"
                >
                  Search
                </button>
              </div>
            </form>
          </div>
        </section>

        {/* Quick Access Categories */}
        <section className="py-20 bg-ivory">
          <div className="max-w-7xl mx-auto px-4">
            <h2 className="text-3xl font-heading text-center mb-12 text-navy">
              Browse by Category
            </h2>
            <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-6 gap-6">
              {categories.map((cat) => (
                <Link
                  key={cat.name}
                  to={`/category/${cat.slug}`}
                  className="p-6 text-center rounded-xl border border-champagne/20 hover:border-champagne/40 transition-shadow hover:shadow-luxury"
                >
                  <div className="text-3xl mb-3">{cat.icon}</div>
                  <span className="text-sm font-medium text-navy">{cat.name}</span>
                </Link>
              ))}
            </div>
          </div>
        </section>

        {/* Features */}
        <section className="py-20 bg-ivory-dark">
          <div className="max-w-6xl mx-auto px-4">
            <h2 className="text-3xl font-heading text-center mb-12 text-navy">
              Powerful Features
            </h2>
            <div className="grid md:grid-cols-3 gap-8">
              {[
                {
                  icon: <Brain className="w-8 h-8 text-lavender" />,
                  title: "AI-Powered Search",
                  desc: "Understands natural language queries and finds relevant books based on meaning, not just keywords."
                },
                {
                  icon: <BookOpen className="w-8 h-8 text-dusty" />,
                  title: "Physical Location Finder",
                  desc: "Know exactly where to find each book with building, floor, section, rack, and shelf information."
                },
                {
                  icon: <BarChart3 className="w-8 h-8 text-lavender" />,
                  title: "Smart Recommendations",
                  desc: "Get book suggestions based on your interests and what's available in our catalogue."
                }
              ].map((feature) => (
                <div key={feature.title} className="p-6 rounded-xl border border-champagne/10 bg-ivory/50">
                  <div className="mb-4">{feature.icon}</div>
                  <h3 className="font-heading text-xl mb-2 text-navy">{feature.title}</h3>
                  <p className="text-sm text-dusty">{feature.desc}</p>
                </div>
              ))}
            </div>
          </div>
        </section>

        {/* Assistant CTA */}
        <section className="py-20 bg-gradient-to-r from-navy to-ink">
          <div className="max-w-3xl mx-auto px-4 text-center text-ivory">
            <h2 className="text-3xl font-heading mb-4">
              Need help finding books?
            </h2>
            <p className="mb-8 opacity-90">
              Ask our AI Library Assistant to help you discover the perfect book.
            </p>
            <Link
              to="/assistant"
              className="inline-block px-8 py-4 bg-champagne text-ink font-semibold rounded-xl hover:opacity-90 transition"
            >
              Try the AI Assistant
            </Link>
          </div>
        </section>
      </main>

      {/* Sample records badge */}
      <footer className="py-6 text-center text-sm text-dusty/70">
        <span className="px-2 py-1 bg-champagne/10 rounded-full text-xs">Sample record</span>
      </footer>
    </div>
  );
};

export default Home;