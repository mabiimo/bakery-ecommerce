/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{vue,js,ts}'],
  theme: {
    extend: {
      colors: {
        primary: {
          50: '#fdf8f0',
          100: '#faefd9',
          200: '#f5dca8',
          300: '#efc36d',
          400: '#e8a43b',
          500: '#e08c1e',
          600: '#c87014',
          700: '#a65413',
          800: '#864316',
          900: '#6e3815',
        },
        rose: {
          50: '#fff1f2',
          500: '#f43f5e',
          600: '#e11d48',
        }
      },
      fontFamily: {
        display: ['"Playfair Display"', 'serif'],
        body: ['Inter', 'sans-serif'],
      }
    }
  },
  plugins: []
}
