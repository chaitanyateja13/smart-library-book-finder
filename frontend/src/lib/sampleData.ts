/** Sample data for frontend development/testing */

export const sampleCategories = [
  { id: 1, name: 'Programming', description: 'Learn to code' },
  { id: 2, name: 'Artificial Intelligence', description: 'AI and ML' },
  { id: 3, name: 'Machine Learning', description: 'ML techniques' },
  { id: 4, name: 'Data Science', description: 'Data analysis' },
  { id: 5, name: 'Web Development', description: 'Build websites' },
  { id: 6, name: 'Mathematics', description: 'Math fundamentals' },
  { id: 7, name: 'Physics', description: 'Science of matter' },
  { id: 8, name: 'Biology', description: 'Life sciences' },
  { id: 9, name: 'Business', description: 'Business & management' },
  { id: 10, name: 'History', description: 'Historical topics' }
];

export const sampleBooks = [
  {
    id: 1,
    title: 'Python Programming for Beginners',
    description: 'A comprehensive guide to getting started with Python programming. Learn basics, syntax, and build your first projects.',
    authors: [
      { id: 1, name: 'Dr. Elena Marchetti', biography: 'Python expert with 10+ years experience' }
    ],
    categories: [{ id: 1, name: 'Programming' }],
    availability: 'Available' as const,
    is_sample: true,
    isbn: '978-0123456789',
    publisher: 'Tech Publishing',
    publication_year: 2023,
    location: {
      building: 'Main Library',
      floor: 'First Floor',
      section: 'Computer Science',
      rack: 'A-01',
      shelf: '05'
    }
  },
  {
    id: 2,
    title: 'Machine Learning Fundamentals',
    description: 'Introduction to machine learning concepts, algorithms, and practical applications using Python and scikit-learn.',
    authors: [
      { id: 2, name: 'Prof. Marcus Chen', biography: 'AI researcher and educator' }
    ],
    categories: [{ id: 2, name: 'Artificial Intelligence' }, { id: 3, name: 'Machine Learning' }],
    availability: 'Available' as const,
    is_sample: true,
    isbn: '978-1234567890',
    publisher: 'Global Books',
    publication_year: 2022,
    location: {
      building: 'Main Library',
      floor: 'Second Floor',
      section: 'Science Section',
      rack: 'B-03',
      shelf: '12'
    }
  },
  {
    id: 3,
    title: 'Data Analysis with Python',
    description: 'Master data analysis techniques using pandas, NumPy, and Matplotlib libraries for real-world datasets.',
    authors: [
      { id: 3, name: 'Dr. Aisha Patel', biography: 'Data scientist specializing in analytics' }
    ],
    categories: [{ id: 4, name: 'Data Science' }],
    availability: 'Available' as const,
    is_sample: true,
    isbn: '978-2345678901',
    publisher: 'Learning House',
    publication_year: 2023,
    location: {
      building: 'Main Library',
      floor: 'Second Floor',
      section: 'Science Section',
      rack: 'B-05',
      shelf: '08'
    }
  },
  {
    id: 4,
    title: 'Web Development Complete Guide',
    description: 'Build modern web applications with HTML, CSS, JavaScript, and React from scratch.',
    authors: [
      { id: 4, name: 'Prof. James Richardson', biography: 'Full-stack developer and educator' }
    ],
    categories: [{ id: 5, name: 'Web Development' }],
    availability: 'Issued' as const,
    is_sample: true,
    publisher: 'Academic Press',
    publication_year: 2024,
    location: {
      building: 'Main Library',
      floor: 'First Floor',
      section: 'Computer Science',
      rack: 'C-01',
      shelf: '15'
    }
  },
  {
    id: 5,
    title: 'Calculus Essentials',
    description: 'Master the fundamentals of calculus including limits, derivatives, and integrals with practical examples.',
    authors: [
      { id: 5, name: 'Prof. Sarah Williams', biography: 'Mathematician with expertise in education' }
    ],
    categories: [{ id: 6, name: 'Mathematics' }],
    availability: 'Available' as const,
    is_sample: true,
    isbn: null,
    publisher: 'Insight Publishers',
    publication_year: 2023,
    location: {
      building: 'Main Library',
      floor: 'Third Floor',
      section: 'Mathematics',
      rack: 'D-01',
      shelf: '03'
    }
  }
];