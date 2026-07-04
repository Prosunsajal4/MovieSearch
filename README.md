# Movie Search Application

⚠️ **Important:** Update the OMDb API key before deployment!

## API Key Required

A fully-featured movie search application with detailed movie information, posters, and pagination.

## Features

- **Search Movies**: Search for movies by title with instant results
- **Movie Details**: Click on any movie to view detailed information in a modal
- **Posters**: Display movie posters (or placeholders when unavailable)
- **Pagination**: Navigate through search results with a clean pagination interface
- **Responsive Design**: Fully responsive UI that works on desktop and mobile devices

## Technical Details

### API
- Uses OMDb API (https://www.omdbapi.com/)
- API Key: 8b0d5da2

### Technologies
- HTML5
- CSS3 (with Flexbox, Grid, and responsive design)
- JavaScript ES6+

### Project Structure
- `index.html` - Main application
- `package.json` - Project metadata and scripts
- `vercel.json` - Vercel deployment configuration

### Local Development

```bash
# Install dependencies
npm install

# Start development
npm run dev
```

### Deployment

This application is optimized for deployment to Vercel:

1. Push to GitHub
2. Connect your repository to Vercel
3. Deploy

The application uses static hosting, so all API calls are made from the client side.