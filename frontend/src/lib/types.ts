/** TypeScript types for Smart Library Book Finder */

export interface Book {
  id: number;
  title: string;
  description: string | null;
  isbn: string | null;
  publisher: string | null;
  publication_year: number | null;
  is_sample: boolean;
  availability: 'Available' | 'Issued' | 'Unavailable';
  categories: Category[];
  authors: Author[];
  location: Location | null;
  created_at: string | null;
  updated_at: string | null;
}

export interface Author {
  id: number;
  name: string;
  biography: string | null;
  birth_year: number | null;
  death_year: number | null;
}

export interface Category {
  id: number;
  name: string;
  description: string | null;
  book_count?: number;
}

export interface Location {
  id: number;
  building: string;
  floor: string;
  section: string;
  rack: string | null;
  shelf: string | null;
}

export interface SearchResult {
  id: number;
  title: string;
  authors: string[];
  availability: string;
  is_sample: boolean;
  category: string;
}

export interface AssistantResponse {
  query: string;
  response: string;
  books: SearchResult[];
  has_results: boolean;
}