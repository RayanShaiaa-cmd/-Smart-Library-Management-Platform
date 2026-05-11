let activeMemberId = null;

document.addEventListener('DOMContentLoaded', () => {
    switchTab('catalog');
    
    // Forms
    document.getElementById('add-book-form').addEventListener('submit', handleAddBook);
    document.getElementById('add-member-form').addEventListener('submit', handleAddMember);
});

async function switchTab(tab) {
    // UI Update
    document.querySelectorAll('.view').forEach(v => v.classList.remove('active'));
    document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
    document.querySelectorAll('nav a').forEach(a => a.classList.remove('active'));

    document.getElementById(`view-${tab}`).classList.add('active');
    document.getElementById(`btn-${tab}`).classList.add('active');
    
    // Data Loading
    if (tab === 'catalog') {
        await loadBooks();
        await loadStats();
    } else if (tab === 'management') {
        await loadMembers();
        await loadBooksAdmin();
    } else if (tab === 'records') {
        await loadRecords();
    }
}

// --- Books Management ---
async function loadBooksAdmin() {
    const tableBody = document.querySelector('#books-admin-table tbody');
    tableBody.innerHTML = '<tr><td colspan="5">Loading...</td></tr>';
    
    const response = await fetch('/api/books');
    const books = await response.json();
    tableBody.innerHTML = '';
    
    books.forEach(book => {
        const row = document.createElement('tr');
        row.innerHTML = `
            <td>${book.ID}</td>
            <td>${book.Title}</td>
            <td>${book.Author}</td>
            <td>${book.Available ? 'Available' : 'Borrowed'}</td>
            <td>
                <button class="action-btn btn-delete" onclick="deleteBook(${book.ID})">Delete</button>
            </td>
        `;
        tableBody.appendChild(row);
    });
}

async function deleteBook(id) {
    if (!confirm('Are you sure?')) return;
    const response = await fetch(`/api/books/${id}`, { method: 'DELETE' });
    const result = await response.json();
    alert(result.message);
    loadBooksAdmin();
}

// --- Books ---
async function loadBooks() {
    const grid = document.getElementById('book-grid');
    grid.innerHTML = '<p>Loading...</p>';
    const response = await fetch('/api/books');
    const books = await response.json();
    grid.innerHTML = '';
    
    books.forEach((book, index) => {
        const card = document.createElement('div');
        card.className = 'book-card reveal';
        card.style.animationDelay = `${index * 0.05}s`;
        
        const status = book.Available ? 'Available' : 'Borrowed';
        const badgeColor = book.Available ? '#10b981' : '#ef4444';
        
        card.innerHTML = `
            <div class="book-cover">
                <span class="book-badge" style="color:${badgeColor}; border-color:${badgeColor}">${status}</span>
                <i data-lucide="book" style="width:40px; color:var(--accent-primary)"></i>
            </div>
            <div class="book-info">
                <h3>${book.Title}</h3>
                <p class="author">${book.Author}</p>
            </div>
            <div class="book-footer">
                <button class="btn-primary" onclick="initAction(${book.ID}, '${book.Available ? 'borrow' : 'return'}')">
                    ${book.Available ? 'Borrow' : 'Return'}
                </button>
            </div>
        `;
        grid.appendChild(card);
    });
    lucide.createIcons();
}

async function handleAddBook(e) {
    e.preventDefault();
    const formData = new FormData(e.target);
    const data = Object.fromEntries(formData.entries());
    
    const response = await fetch('/api/books', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(data)
    });
    
    const result = await response.json();
    alert(result.message);
    if (result.success) {
        e.target.reset();
        switchTab('catalog');
    }
}

// --- Members ---
async function loadMembers() {
    const tableBody = document.querySelector('#members-table tbody');
    tableBody.innerHTML = '<tr><td colspan="7">Loading members...</td></tr>';
    
    const response = await fetch('/api/members');
    const members = await response.json();
    tableBody.innerHTML = '';
    
    members.forEach(member => {
        const row = document.createElement('tr');
        row.innerHTML = `
            <td>${member.ID}</td>
            <td>${member.Name}</td>
            <td>${member.Email}</td>
            <td>${member.Phone}</td>
            <td>${member.Borrowed_books.length}</td>
            <td>$${member.Fine_balance}</td>
            <td>
                <button class="action-btn btn-edit" onclick="payFine(${member.ID})">Pay Fine</button>
                <button class="action-btn btn-delete" onclick="deleteMember(${member.ID})">Delete</button>
            </td>
        `;
        tableBody.appendChild(row);
    });
}

async function handleAddMember(e) {
    e.preventDefault();
    const formData = new FormData(e.target);
    const data = Object.fromEntries(formData.entries());
    
    const response = await fetch('/api/members', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(data)
    });
    
    const result = await response.json();
    alert(result.message);
    if (result.success) {
        e.target.reset();
        loadMembers();
    }
}

async function deleteMember(id) {
    if (!confirm('Are you sure?')) return;
    const response = await fetch(`/api/members/${id}`, { method: 'DELETE' });
    const result = await response.json();
    alert(result.message);
    loadMembers();
}

async function payFine(id) {
    const amount = prompt("Enter payment amount:");
    if (!amount || isNaN(amount)) return;
    
    const response = await fetch('/api/pay_fine', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ member_id: id, amount: parseFloat(amount) })
    });
    const result = await response.json();
    alert(result.message);
    loadMembers();
}

// --- Borrow / Return Workflow ---
let pendingBookId = null;
let pendingAction = null;

function initAction(bookId, action) {
    pendingBookId = bookId;
    pendingAction = action;
    showMemberSelector();
}

async function showMemberSelector() {
    const select = document.getElementById('global-member-select');
    const response = await fetch('/api/members');
    const members = await response.json();
    
    select.innerHTML = members.map(m => `<option value="${m.ID}">${m.Name} (ID: ${m.ID})</option>`).join('');
    document.getElementById('member-selector-overlay').style.display = 'flex';
}

async function confirmMember() {
    activeMemberId = document.getElementById('global-member-select').value;
    document.getElementById('member-selector-overlay').style.display = 'none';
    
    const endpoint = pendingAction === 'borrow' ? '/api/borrow' : '/api/return';
    const response = await fetch(endpoint, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ member_id: activeMemberId, book_id: pendingBookId })
    });
    
    const result = await response.json();
    alert(result.message);
    switchTab('catalog');
}

// --- Records ---
async function loadRecords() {
    const tableBody = document.querySelector('#records-table tbody');
    tableBody.innerHTML = '<tr><td colspan="5">Loading history...</td></tr>';
    
    const response = await fetch('/api/records');
    const records = await response.json();
    tableBody.innerHTML = '';
    
    records.forEach(record => {
        const row = document.createElement('tr');
        const status = record.Returned ? '<span style="color:#10b981">Returned</span>' : '<span style="color:#ef4444">Active</span>';
        row.innerHTML = `
            <td>${record['Member ID']}</td>
            <td>${record['Book ID']}</td>
            <td>${record['From Date']}</td>
            <td>${record['To Date']}</td>
            <td>${status}</td>
        `;
        tableBody.appendChild(row);
    });
}

// --- Stats ---
async function loadStats() {
    const response = await fetch('/api/stats');
    const stats = await response.json();
    document.getElementById('stat-total-books').textContent = stats.total_books;
    document.getElementById('stat-total-members').textContent = stats.total_members;
}
