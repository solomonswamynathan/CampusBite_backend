const API_BASE = '';
const getToken = () => localStorage.getItem('token');
const getHeaders = () => {
    const token = getToken();
    if (!token) {
        window.location.href = '/admin/login';
        return {};
    }
    return {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/json'
    };
};

async function fetchDashboard() {
    try {
        const headers = getHeaders();
        const response = await fetch('/api/admin/dashboard', { headers });
        if (response.status === 401 || response.status === 403) {
            localStorage.removeItem('token');
            return window.location.href = '/admin/login';
        }
        if (!response.ok) throw new Error('Failed to fetch dashboard');
        const data = await response.json();
        document.getElementById('totalVendors').textContent = data.total_vendors;
        document.getElementById('totalStudents').textContent = data.total_students;
        document.getElementById('activeOrders').textContent = data.active_orders;
        document.getElementById('completedOrders').textContent = data.completed_orders;
        document.getElementById('cancelledOrders').textContent = data.cancelled_orders;
    } catch (error) {
        console.error('Dashboard error:', error);
    }
}

async function fetchVendors() {
    try {
        const response = await fetch('/api/admin/vendors', { headers: getHeaders() });
        if (response.status === 401 || response.status === 403) {
            localStorage.removeItem('token');
            return window.location.href = '/admin/login';
        }
        if (!response.ok) throw new Error('Failed to fetch vendors');
        const vendors = await response.json();
        const tbody = document.getElementById('vendorsTable');
        tbody.innerHTML = vendors.map(v => `
            <tr>
                <td>${v.id}</td>
                <td>${v.vendor_name}</td>
                <td>${v.brand_name}</td>
                <td>${v.user.mobile}</td>
                <td><span class="badge ${v.user.is_active ? 'badge-success' : 'badge-danger'}">${v.user.is_active ? 'Active' : 'Inactive'}</span></td>
                <td><span class="badge ${v.is_approved ? 'badge-success' : 'badge-danger'}">${v.is_approved ? 'Yes' : 'No'}</span></td>
                <td>
                    ${!v.is_approved ? `<button class="btn btn-success" onclick="approveVendor(${v.id})">Approve</button>` : ''}
                    ${v.user.is_active ? `<button class="btn btn-danger" onclick="deactivateVendor(${v.id})">Deactivate</button>` : ''}
                </td>
            </tr>
        `).join('');
    } catch (error) {
        console.error('Vendors error:', error);
    }
}

async function fetchStudents() {
    try {
        const response = await fetch('/api/admin/students', { headers: getHeaders() });
        if (response.status === 401 || response.status === 403) {
            localStorage.removeItem('token');
            return window.location.href = '/admin/login';
        }
        if (!response.ok) throw new Error('Failed to fetch students');
        const students = await response.json();
        const tbody = document.getElementById('studentsTable');
        tbody.innerHTML = students.map(s => `
            <tr>
                <td>${s.id}</td>
                <td>${s.name}</td>
                <td>${s.college_id}</td>
                <td>${s.user.mobile}</td>
                <td>${s.email || 'N/A'}</td>
                <td><span class="badge ${s.user.is_active ? 'badge-success' : 'badge-danger'}">${s.user.is_active ? 'Active' : 'Inactive'}</span></td>
                <td><span class="badge ${s.is_approved ? 'badge-success' : 'badge-danger'}">${s.is_approved ? 'Yes' : 'No'}</span></td>
                <td>
                    ${!s.is_approved ? `<button class="btn btn-success" onclick="approveStudent(${s.id})">Approve</button>` : ''}
                </td>
            </tr>
        `).join('');
    } catch (error) {
        console.error('Students error:', error);
    }
}

async function fetchOrders() {
    try {
        const response = await fetch('/api/admin/orders', { headers: getHeaders() });
        if (response.status === 401 || response.status === 403) {
            localStorage.removeItem('token');
            return window.location.href = '/admin/login';
        }
        if (!response.ok) throw new Error('Failed to fetch orders');
        const orders = await response.json();
        const tbody = document.getElementById('ordersTable');
        tbody.innerHTML = orders.map(o => `
            <tr>
                <td>${o.id}</td>
                <td>${o.student_id}</td>
                <td>${o.vendor_id}</td>
                <td>₹${o.total_amount}</td>
                <td><span class="badge badge-success">${o.status}</span></td>
                <td>${new Date(o.created_at).toLocaleString()}</td>
            </tr>
        `).join('');
    } catch (error) {
        console.error('Orders error:', error);
    }
}

async function approveVendor(id) {
    await fetch(`/api/admin/vendors/${id}/approve`, { method: 'PUT', headers: getHeaders() });
    fetchVendors();
}

async function deactivateVendor(id) {
    await fetch(`/api/admin/vendors/${id}/deactivate`, { method: 'PUT', headers: getHeaders() });
    fetchVendors();
}

async function approveStudent(id) {
    await fetch(`/api/admin/students/${id}/approve`, { method: 'PUT', headers: getHeaders() });
    fetchStudents();
}
