// Prices page
async function loadPrices() {
    const res = await fetch('/api/price/all');
    const data = await res.json();
    const tbody = document.querySelector('#prices-table tbody');
    if (!tbody) return;
    tbody.innerHTML = '';
    data.forEach(p => {
        const tr = document.createElement('tr');
        tr.innerHTML = `
            <td>${p.id}</td>
            <td>${p.name}</td>
            <td>£${Number(p.price).toFixed(2)}</td>
            <td>${p.offer || ''}</td>
        `;
        tbody.appendChild(tr);
    });
}

// Inventory page
async function loadInventory() {
    const res = await fetch('/api/inventory/all');
    const data = await res.json();
    const tbody = document.querySelector('#inventory-table tbody');
    if (!tbody) return;
    tbody.innerHTML = '';
    data.forEach(item => {
        const tr = document.createElement('tr');
        tr.innerHTML = `
            <td>${item.id}</td>
            <td>${item.product_name}</td>
            <td>${item.quantity}</td>
            <td>${item.low_stock ? 'Yes' : 'No'}</td>
        `;
        tbody.appendChild(tr);
    });
}

async function loadLowStock() {
    const res = await fetch('/api/inventory/warnings');
    const data = await res.json();
    const list = document.querySelector('#warnings-list');
    if (!list) return;
    list.innerHTML = '';
    if (data.length === 0) {
        const li = document.createElement('li');
        li.className = 'list-group-item';
        li.textContent = 'No low stock items.';
        list.appendChild(li);
        return;
    }
    data.forEach(w => {
        const li = document.createElement('li');
        li.className = 'list-group-item list-group-item-warning';
        li.textContent = `${w.product_name} – qty ${w.quantity} (${w.message})`;
        list.appendChild(li);
    });
}

// Finance page
async function submitFinance(event) {
    event.preventDefault();
    const nameEl = document.getElementById('finance-customer');
    const amountEl = document.getElementById('finance-amount');
    const resultEl = document.getElementById('finance-result');

    const payload = {
        customer_name: nameEl.value,
        amount: Number(amountEl.value)
    };

    const res = await fetch('/api/finance/apply', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify(payload)
    });

    const data = await res.json();

    resultEl.classList.remove('d-none', 'alert-success', 'alert-danger');
    if (data.status === 'APPROVED') {
        resultEl.classList.add('alert-success');
        resultEl.textContent = `Approved! Application ID: ${data.application_id}, Ref: ${data.provider_ref}`;
    } else {
        resultEl.classList.add('alert-danger');
        resultEl.textContent = `Rejected. Application ID: ${data.application_id}`;
    }

    // refresh table
    loadFinanceApps();
}

async function loadFinanceApps() {
    const res = await fetch('/api/finance/all');
    const data = await res.json();
    const tbody = document.querySelector('#finance-table tbody');
    if (!tbody) return;
    tbody.innerHTML = '';
    data.forEach(a => {
        const tr = document.createElement('tr');
        tr.innerHTML = `
            <td>${a.id}</td>
            <td>${a.customer_name}</td>
            <td>£${Number(a.amount).toFixed(2)}</td>
            <td>${a.status}</td>
            <td>${new Date(a.created_at).toLocaleString()}</td>
        `;
        tbody.appendChild(tr);
    });
}

// Reports page
async function loadPerformance() {
    const res = await fetch('/api/report/performance');
    const data = await res.json();
    const card = document.getElementById('report-card');
    if (!card) return;

    document.getElementById('rep-total-sales').textContent = data.total_sales;
    document.getElementById('rep-total-revenue').textContent = data.total_revenue.toFixed(2);
    document.getElementById('rep-top-product').textContent = data.top_product || 'N/A';
    document.getElementById('rep-top-qty').textContent = data.top_product_quantity;

    card.classList.remove('d-none');
}
