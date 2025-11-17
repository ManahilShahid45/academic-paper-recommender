// Academic Paper Recommender - Main JavaScript functionality

document.addEventListener('DOMContentLoaded', function() {
    initializeApp();
});

function initializeApp() {
    // Initialize tooltips
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    const tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    // Load initial visualizations
    loadResearchTrends();
    loadCitationNetwork();

    // Set up event listeners
    setupEventListeners();
}

function setupEventListeners() {
    // Search form enhancement
    const searchForm = document.querySelector('form[action*="search"]');
    if (searchForm) {
        searchForm.addEventListener('submit', enhanceSearch);
    }

    // Interest input auto-complete
    const interestsInput = document.getElementById('interests');
    if (interestsInput) {
        setupInterestsAutocomplete(interestsInput);
    }

    // Paper saving functionality
    setupPaperSaving();
}

function enhanceSearch(event) {
    const searchInput = event.target.querySelector('input[name="query"]');
    const query = searchInput.value.trim();
    
    if (query.length < 2) {
        showToast('Please enter at least 2 characters for search', 'warning');
        event.preventDefault();
        return;
    }

    // Show loading state
    const submitBtn = event.target.querySelector('button[type="submit"]');
    const originalText = submitBtn.innerHTML;
    submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Searching...';
    submitBtn.disabled = true;

    // Re-enable button after 3 seconds (in case of slow response)
    setTimeout(() => {
        submitBtn.innerHTML = originalText;
        submitBtn.disabled = false;
    }, 3000);
}

function setupInterestsAutocomplete(input) {
    const commonInterests = [
        'machine learning', 'deep learning', 'natural language processing',
        'computer vision', 'data science', 'artificial intelligence',
        'neural networks', 'reinforcement learning', 'computer science',
        'data mining', 'big data', 'cloud computing', 'cybersecurity',
        'software engineering', 'database systems', 'human computer interaction',
        'robotics', 'internet of things', 'blockchain', 'quantum computing'
    ];

    let currentFocus = -1;

    input.addEventListener('input', function(e) {
        const val = this.value;
        closeAllLists();
        if (!val) return false;
        
        currentFocus = -1;
        
        const list = document.createElement('div');
        list.setAttribute('id', 'interests-autocomplete-list');
        list.setAttribute('class', 'autocomplete-items');
        this.parentNode.appendChild(list);

        commonInterests.forEach(interest => {
            if (interest.substr(0, val.length).toLowerCase() === val.toLowerCase()) {
                const item = document.createElement('div');
                item.innerHTML = `<strong>${interest.substr(0, val.length)}</strong>${interest.substr(val.length)}`;
                item.innerHTML += `<input type='hidden' value='${interest}'>`;
                item.addEventListener('click', function(e) {
                    input.value = interest;
                    closeAllLists();
                });
                list.appendChild(item);
            }
        });
    });

    input.addEventListener('keydown', function(e) {
        let items = document.getElementById('interests-autocomplete-list');
        if (items) items = items.getElementsByTagName('div');
        
        if (e.keyCode == 40) { // Down arrow
            currentFocus++;
            addActive(items);
        } else if (e.keyCode == 38) { // Up arrow
            currentFocus--;
            addActive(items);
        } else if (e.keyCode == 13) { // Enter
            e.preventDefault();
            if (currentFocus > -1 && items) {
                items[currentFocus].click();
            }
        }
    });

    function addActive(items) {
        if (!items) return false;
        removeActive(items);
        if (currentFocus >= items.length) currentFocus = 0;
        if (currentFocus < 0) currentFocus = items.length - 1;
        items[currentFocus].classList.add('autocomplete-active');
    }

    function removeActive(items) {
        for (let i = 0; i < items.length; i++) {
            items[i].classList.remove('autocomplete-active');
        }
    }

    function closeAllLists() {
        const items = document.getElementsByClassName('autocomplete-items');
        for (let i = 0; i < items.length; i++) {
            if (items[i].parentNode) {
                items[i].parentNode.removeChild(items[i]);
            }
        }
    }

    document.addEventListener('click', function(e) {
        closeAllLists();
    });
}

function setupPaperSaving() {
    // Load saved papers from localStorage
    let savedPapers = JSON.parse(localStorage.getItem('savedPapers') || '[]');
    
    // Update save buttons state
    document.querySelectorAll('.btn-outline-success').forEach(btn => {
        const paperId = btn.getAttribute('onclick')?.match(/'([^']+)'/)?.[1];
        if (paperId && savedPapers.includes(paperId)) {
            btn.innerHTML = '<i class="fas fa-bookmark"></i> Saved';
            btn.classList.remove('btn-outline-success');
            btn.classList.add('btn-success');
        }
        
        btn.addEventListener('click', function() {
            const paperId = this.getAttribute('onclick')?.match(/'([^']+)'/)?.[1];
            if (paperId) {
                toggleSavePaper(paperId, this);
            }
        });
    });
}

function toggleSavePaper(paperId, button) {
    let savedPapers = JSON.parse(localStorage.getItem('savedPapers') || '[]');
    const paperTitle = button.closest('.card').querySelector('.card-title').textContent;
    
    if (savedPapers.includes(paperId)) {
        // Remove from saved
        savedPapers = savedPapers.filter(id => id !== paperId);
        button.innerHTML = '<i class="fas fa-bookmark"></i> Save';
        button.classList.remove('btn-success');
        button.classList.add('btn-outline-success');
        showToast(`Removed "${paperTitle}" from saved papers`, 'info');
    } else {
        // Add to saved
        savedPapers.push(paperId);
        button.innerHTML = '<i class="fas fa-bookmark"></i> Saved';
        button.classList.remove('btn-outline-success');
        button.classList.add('btn-success');
        showToast(`Saved "${paperTitle}" to your library`, 'success');
    }
    
    localStorage.setItem('savedPapers', JSON.stringify(savedPapers));
}

function loadResearchTrends() {
    fetch('/api/trends')
        .then(response => {
            if (!response.ok) {
                throw new Error('Network response was not ok');
            }
            return response.json();
        })
        .then(data => {
            renderTrendsChart(data);
        })
        .catch(error => {
            console.error('Error loading trends:', error);
            // Show fallback message
            document.getElementById('trends-chart').innerHTML = '<p class="text-muted">Trends data not available</p>';
        });
}

function renderTrendsChart(trendsData) {
    const years = Object.keys(trendsData).sort();
    const allKeywords = new Set();
    
    // Collect all unique keywords
    years.forEach(year => {
        Object.keys(trendsData[year]).forEach(keyword => {
            allKeywords.add(keyword);
        });
    });
    
    // Prepare data for top 5 keywords
    const topKeywords = Array.from(allKeywords).slice(0, 5);
    const traces = topKeywords.map(keyword => {
        const counts = years.map(year => trendsData[year][keyword] || 0);
        return {
            x: years,
            y: counts,
            name: keyword,
            type: 'scatter',
            mode: 'lines+markers'
        };
    });
    
    const layout = {
        title: 'Research Trends Over Time',
        xaxis: { title: 'Year' },
        yaxis: { title: 'Number of Papers' },
        height: 200,
        margin: { t: 30, r: 30, l: 40, b: 40 },
        showlegend: false
    };
    
    const config = {
        displayModeBar: false,
        responsive: true
    };
    
    Plotly.newPlot('trends-chart', traces, layout, config);
}

function loadCitationNetwork() {
    fetch('/api/citation_network')
        .then(response => {
            if (!response.ok) {
                throw new Error('Network response was not ok');
            }
            return response.json();
        })
        .then(data => {
            renderCitationNetwork(data);
        })
        .catch(error => {
            console.error('Error loading citation network:', error);
            // Show fallback message
            document.getElementById('citation-network').innerHTML = '<p class="text-muted">Citation network not available</p>';
        });
}

function renderCitationNetwork(networkData) {
    if (!networkData.nodes || !networkData.edges) {
        document.getElementById('citation-network').innerHTML = '<p class="text-muted">No citation data available</p>';
        return;
    }
    
    // Simple bar chart as fallback since network visualization is complex
    const paperCounts = networkData.nodes.slice(0, 10).map(node => ({
        title: node.title?.substring(0, 20) + (node.title?.length > 20 ? '...' : ''),
        citations: node.citations || 0
    }));
    
    const trace = {
        x: paperCounts.map(p => p.title),
        y: paperCounts.map(p => p.citations),
        type: 'bar',
        marker: {
            color: 'rgb(58, 122, 224)'
        }
    };
    
    const layout = {
        title: 'Top Papers by Citations',
        height: 400,
        margin: { t: 30, r: 30, l: 80, b: 100 },
        xaxis: { tickangle: 45 }
    };
    
    Plotly.newPlot('citation-network', [trace], layout, { displayModeBar: false });
}

function showToast(message, type = 'info') {
    // Create toast container if it doesn't exist
    let toastContainer = document.getElementById('toast-container');
    if (!toastContainer) {
        toastContainer = document.createElement('div');
        toastContainer.id = 'toast-container';
        toastContainer.className = 'toast-container position-fixed top-0 end-0 p-3';
        document.body.appendChild(toastContainer);
    }
    
    const toastId = 'toast-' + Date.now();
    const toastHtml = `
        <div id="${toastId}" class="toast align-items-center text-bg-${type} border-0" role="alert">
            <div class="d-flex">
                <div class="toast-body">
                    ${message}
                </div>
                <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast"></button>
            </div>
        </div>
    `;
    
    toastContainer.insertAdjacentHTML('beforeend', toastHtml);
    
    const toastElement = document.getElementById(toastId);
    const toast = new bootstrap.Toast(toastElement, { delay: 3000 });
    toast.show();
    
    // Remove toast from DOM after it's hidden
    toastElement.addEventListener('hidden.bs.toast', () => {
        toastElement.remove();
    });
}

// Utility functions
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

function formatNumber(num) {
    if (num >= 1000000) {
        return (num / 1000000).toFixed(1) + 'M';
    }
    if (num >= 1000) {
        return (num / 1000).toFixed(1) + 'K';
    }
    return num.toString();
}

// Export functions for global access
window.APP = {
    showToast,
    toggleSavePaper,
    loadResearchTrends,
    loadCitationNetwork
};

// Simple initialization for testing
console.log("Academic Paper Recommender JS loaded successfully!");