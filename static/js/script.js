// JavaScript for interactivity

// Handle stock modal details
document.addEventListener('DOMContentLoaded', function() {
    const stockModal = document.getElementById('stockModal');
    const modalContent = document.getElementById('modalContent');

    stockModal.addEventListener('show.bs.modal', function(event) {
        const button = event.relatedTarget;
        const symbol = button.getAttribute('data-symbol');
        // Simulate stock details (in a real app, fetch from backend)
        const details = {
            'AAPL': 'Apple Inc. - Current Price: $150.00, Change: +2.5%, Market Cap: $2.5T',
            'GOOGL': 'Alphabet Inc. - Current Price: $2800.00, Change: -1.2%, Market Cap: $1.8T',
            'MSFT': 'Microsoft Corp. - Current Price: $300.00, Change: +1.8%, Market Cap: $2.3T',
            'TSLA': 'Tesla Inc. - Current Price: $250.00, Change: +5.0%, Market Cap: $800B'
        };
        modalContent.textContent = details[symbol] || 'Details not available.';
    });

    // Refresh Stocks button (simulate update)
    document.getElementById('refreshStocks').addEventListener('click', function() {
        alert('Stocks refreshed! (Simulated)');
        // In a real app, fetch new data and update cards
    });

    // Search functionality (basic filter simulation)
    document.getElementById('searchBtn').addEventListener('click', function() {
        const query = document.getElementById('stockSearch').value.toUpperCase();
        const cards = document.querySelectorAll('.stock-card');
        cards.forEach(card => {
            const symbol = card.querySelector('.card-title').textContent;
            if (symbol.includes(query) || query === '') {
                card.style.display = 'block';
            } else {
                card.style.display = 'none';
            }
        });
    });
});
