import './globals.css';

export const metadata = {
  title: 'Portfolio Site',
  description: 'Frontend deployed on Vercel with Yandex Cloud API integration',
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="ru">
      <body>{children}</body>
    </html>
  );
}

