import React, { useState, useEffect } from 'react';
import { Link, Routes, Route, useNavigate } from 'react-router-dom';
import axios from 'axios';
import {
  BarChart3,
  BookOpen,
  Users,
  Search,
  Settings,
  LogOut,
  PlusCircle,
  Edit,
  Filter
} from 'lucide-react';

interface Stats {
  total_books: number;
  available_books: number;
  unavailable_books: number;
  categories_count: number;
  recent_books: any[];
}

const AdminDashboard: React.FC = () => {
  const navigate = useNavigate();
  const [stats, setStats] = useState<Stats | null>(null);
  const [showLogoutConfirm, setShowLogoutConfirm] = useState(false);

  useEffect(() => {
    // Check auth
    const token = localStorage.getItem('adminToken');
    if (!token) {
      navigate('/admin/login');
      return;
    }

    fetchStats();
  }, [navigate]);

  const fetchStats = async () => {
    try {
      const response = await axios.get('/api/books');
      const books = response.data;

      const categories = new Set(books.map((b: any) => b.categories?.map((c: any) => c.name)).flat()).size;

      setStats({
        total_books: books.length,
        available_books: books.filter((b: any) => b.availability === 'Available').length,
        unavailable_books: books.filter((b: any) => b.availability !== 'Available').length,
        categories_count: categories,
        recent_books: books.slice(0, 5)
      });
    } catch (error) {
      console.error('Error fetching stats:', error);
    }
  };

  const handleLogout = () => {
    localStorage.removeItem('adminToken');
    delete axios.defaults.headers.common['Authorization'];
    navigate('/admin/login');
  };

  if (!stats) {
    return (
      <div className="min-h-screen bg-ivory text-ink">
        <div className="max-w-7xl mx-auto px-4 py-8">
          <div className="text-center py-20">
            <BarChart3 className="w-12 h-12 mx-auto text-champagne/30 mb-4 animate-spin" />
            <p className="text-dusty">Loading dashboard...</p>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-ivory text-ink">
      {/* Header */}
      <header className="sticky top-0 z-40 bg-ivory/95 backdrop-blur-xs border-b border-champagne/20">
        <div className="max-w-7xl mx-auto px-4 py-4">
          <div className="flex justify-between items-center">
            <Link to="/" className="text-2xl font-heading font-semibold text-navy">
              <span className="text-ink">Smart </span>
              <span className="text-navy">Library</span>
              <span className="text-navy">Admin</span>
            </Link>
            <div className="flex items-center gap-4">
              <Link
                to="/admin/dashboard"
                className="flex items-center gap-2 px-3 py-2 rounded-xl hover:bg-champagne/10 transition text-sm"
              >
                Dashboard
              </Link>
              <Link
                to="/admin/books/new"
                className="flex items-center gap-2 px-3 py-2 rounded-xl hover:bg-champagne/10 transition text-sm"
              >
                <PlusCircle className="w-4 h-4" />
                Add Book
              </Link>
              <button
                onClick={() => setShowLogoutConfirm(true)}
                className="flex items-center gap-2 px-3 py-2 rounded-xl hover:bg-red-50 transition text-sm text-red-600"
              >
                <LogOut className="w-4 h-4" />
                Logout
              </button>
            </div>
          </div>
        </div>
      </header>

      {/* Stats Overview */}
      <div className="max-w-7xl mx-auto px-4 py-8">
        <h1 className="text-3xl font-heading text-navy mb-8">Dashboard</h1>

        <div className="grid md:grid-cols-4 gap-6 mb-8">
          <StatCard
            title="Total Books"
            value={stats.total_books}
            icon={<BookOpen className="w-6 h-6" />}
            bg="bg-champagne/10"
          />
          <StatCard
            title="Available"
            value={stats.available_books}
            icon={<BookOpen className="w-6 h-6" />}
            bg="bg-green-50"
          />
          <StatCard
            title="Unavailable"
            value={stats.unavailable_books}
            icon={<BookOpen className="w-6 h-6" />}
            bg="bg-orange-50"
          />
          <StatCard
            title="Categories"
            value={stats.categories_count}
            icon={<Filter className="w-6 h-6" />}
            bg="bg-lavender/10"
          />
        </div>

        {/* Recent Books */}
        <section className="bg-ivory rounded-xl border border-champagne/20 p-6 shadow-luxury">
          <h2 className="font-heading text-xl text-navy mb-4">Recently Added Books</h2>
          {stats.recent_books.length > 0 ? (
            <div className="space-y-3">
              {stats.recent_books.map((book: any) => (
                <div key={book.id} className="p-4 bg-champagne/5 rounded-lg">
                  <h3 className="font-medium text-navy">{book.title}</h3>
                  <p className="text-sm text-dusty">by {book.authors?.map((a: any) => a.name).join(', ') || 'Unknown'}</p>
                  <div className="text-xs text-gray-500 mt-1">
                    {book.categories?.map((c: any) => c.name).join(', ')} • {book.availability}
                  </div>
                </div>
              ))}
            </div>
          ) : (
            <p className="text-dusty py-8 text-center">No books in catalogue yet.</p>
          )}
        </section>
      </div>

      {/* Logout Confirmation Modal */}
      {showLogoutConfirm && (
        <div className="fixed inset-0 bg-black/50 flex items-center justify-center z-50">
          <div className="bg-ivory rounded-xl p-6 max-w-sm w-full">
            <h3 className="font-heading text-lg text-navy mb-4">Confirm Logout</h3>
            <p className="text-dusty mb-6">Are you sure you want to logout?</p>
            <div className="flex gap-3 justify-end">
              <button
                onClick={() => setShowLogoutConfirm(false)}
                className="px-4 py-2 rounded-xl border border-champagne/30 text-dusty hover:bg-champagne/10 transition"
              >
                Cancel
              </button>
              <button
                onClick={handleLogout}
                className="px-4 py-2 rounded-xl bg-navy text-ivory hover:opacity-90 transition"
              >
                Logout
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

interface StatCardProps {
  title: string;
  value: number;
  icon: React.ReactNode;
  bg: string;
}

const StatCard: React.FC<StatCardProps> = ({ title, value, icon, bg }) => (
  <div className="bg-ivory rounded-xl border border-champagne/20 p-6 shadow-luxury">
    <div className="flex items-center justify-between">
      <div>
        <p className="text-sm text-dusty">{title}</p>
        <h3 className="font-heading text-2xl text-navy">{value}</h3>
      </div>
      <div className={`w-12 h-12 ${bg} rounded-xl flex items-center justify-center text-navy`}>
        {icon}
      </div>
    </div>
  </div>
);

export default AdminDashboard;