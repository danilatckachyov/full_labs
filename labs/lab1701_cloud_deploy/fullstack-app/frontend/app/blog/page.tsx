type Book = {
  id: number;
  title: string;
  author: string;
};

async function getBooks(): Promise<Book[]> {
  const apiUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
  const response = await fetch(`${apiUrl}/api/v1/books`, { cache: 'no-store' });
  if (!response.ok) {
    return [];
  }
  return response.json();
}

export default async function BlogPage() {
  const books = await getBooks();
  return (
    <main>
      <h1>Books from API</h1>
      <ul>
        {books.map((book) => (
          <li key={book.id}>
            <strong>{book.title}</strong> — {book.author}
          </li>
        ))}
      </ul>
    </main>
  );
}

