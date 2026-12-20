/** @type {import('tailwindcss').Config} */
export default { content: ['./index.html', './src/**/*.{ts,tsx}'], theme: { extend: { colors: { ink: '#1d1d1f', paper: '#f5f5f7', blue: '#0066cc' }, maxWidth: { page: '1440px' }, fontFamily: { sans: ['system-ui', '-apple-system', 'BlinkMacSystemFont', 'sans-serif'] } } }, plugins: [] };
