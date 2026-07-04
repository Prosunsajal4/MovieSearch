// Replace with a valid OMDb API key
const API_KEY = 'YOUR_VALID_API_KEY';

async function testAPI() {
    if (API_KEY === 'YOUR_VALID_API_KEY') {
        console.log('⚠️  Please update API_KEY with a valid key from https://www.omdbapi.com/apikey.aspx');
        return;
    }
    
    try {
        const response = await fetch(
            'https://www.omdbapi.com/?apikey=' + API_KEY + '&s=Guardians+of+the+Galaxy'
        );
        const data = await response.json();
        
        if (data.Response === 'True') {
            console.log('✅ API key is valid and working!');
            console.log('Found', data.Search.length, 'movies');
            console.log('Sample:', data.Search[0].Title);
        } else {
            console.log('❌ API key is INVALID:', data.Error || 'Unknown error');
        }
    } catch (error) {
        console.error('❌ API test failed:', error);
    }
}

testAPI();