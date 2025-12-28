/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  darkMode: 'class',
  theme: {
    extend: {
      colors: {
        background: '#09090b', // Zinc 950
        surface: '#18181b',    // Zinc 900
        primary: '#3b82f6',    // Blue 500
        secondary: '#a1a1aa',  // Zinc 400
        accent: '#8b5cf6',     // Violet 500
      }
    },
  },
  plugins: [],
}
