import React from 'react';
import { Routes, Route, Navigate } from 'react-router-dom';
import Home from './pages/Home';
import Explore from './pages/Explore';
import BookDetails from './pages/BookDetails';
import Assistant from './pages/Assistant';
import Category from './pages/Category';
import AdminLogin from './pages/admin/AdminLogin';
import AdminDashboard from './pages/admin/AdminDashboard';
import AddBook from './pages/admin/AddBook';
import EditBook from './pages/admin/EditBook';

function App() {
  return (
    <div className="min-h-screen bg-ivory text-ink">
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/explore" element={<Explore />} />
        <Route path="/books/:id" element={<BookDetails />} />
        <Route path="/category/:name" element={<Category />} />
        <Route path="/assistant" element={<Assistant />} />
        <Route path="/admin/login" element={<AdminLogin />} />
        <Route path="/admin/dashboard" element={<AdminDashboard />} />
        <Route path="/admin/books/new" element={<AddBook />} />
        <Route path="/admin/books/:id/edit" element={<EditBook />} />
        <Route path="*" element={<Navigate to="/" replace />} />
      </Routes>
    </div>
  );
}

export default App;