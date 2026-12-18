import React from 'react';

const Footer: React.FC = () => {
  return (
    <footer className="bg-ivory-dark border-t border-champagne/20 py-6 mt-12">
      <div className="max-w-7xl mx-auto px-4 text-center">
        <p className="text-sm text-dusty">
          Smart Library Book Finder AI - © 2024
        </p>
        <p className="text-xs text-dusty/70 mt-1">
          AI-powered book discovery system. All books are sample records for demonstration.
        </p>
      </div>
    </footer>
  );
};

export default Footer;