document.addEventListener('DOMContentLoaded', () => {
    updateNavbar();
    updateCartBadge();
});

// Update navbar items dynamically based on token/login status
function updateNavbar() {
    const authContainer = document.getElementById('nav-auth-container');
    if (!authContainer) return;
    
    const user = getUserInfo();
    
    if (user) {
        let ownerLink = '';
        if (user.user_type === 'owner') {
            ownerLink = `<li><a href="owner.html" class="nav-link">Owner Panel</a></li>`;
        }
        
        authContainer.innerHTML = `
            <ul class="nav-links" style="margin-right: 20px;">
                <li><a href="index.html" class="nav-link">Home</a></li>
                ${ownerLink}
                <li><a href="profile.html" class="nav-link">My Orders</a></li>
                <li class="cart-badge-container">
                    <a href="cart.html" class="nav-link">Cart
                        <span id="cart-badge" class="cart-count" style="display:none;">0</span>
                    </a>
                </li>
            </ul>
            <div class="nav-auth">
                <span style="color:var(--text-secondary); font-size:14px; font-weight:500; margin-right:8px;">
                    Hi, <strong style="color:var(--text-primary);">${user.username}</strong>
                </span>
                <button class="btn btn-secondary btn-sm" onclick="logoutUser()">Logout</button>
            </div>
        `;
    } else {
        authContainer.innerHTML = `
            <ul class="nav-links" style="margin-right: 20px;">
                <li><a href="index.html" class="nav-link">Home</a></li>
            </ul>
            <div class="nav-auth">
                <a href="login.html" class="btn btn-secondary btn-sm">Login</a>
                <a href="register.html" class="btn btn-primary btn-sm">Sign Up</a>
            </div>
        `;
    }
    
    // Highlight the active page link
    const currentPath = window.location.pathname.split('/').pop() || 'index.html';
    const links = document.querySelectorAll('.nav-link');
    links.forEach(link => {
        if (link.getAttribute('href') === currentPath) {
            link.classList.add('active');
        }
    });
}

// Refresh the cart indicator counter
async function updateCartBadge() {
    const badge = document.getElementById('cart-badge');
    if (!badge) return;
    
    const user = getUserInfo();
    if (!user) {
        badge.style.display = 'none';
        return;
    }
    
    try {
        const cartItems = await apiRequest('cart/');
        const totalItems = cartItems.reduce((acc, item) => acc + item.quantity, 0);
        if (totalItems > 0) {
            badge.textContent = totalItems;
            badge.style.display = 'flex';
        } else {
            badge.style.display = 'none';
        }
    } catch (err) {
        console.error('Error updating cart badge:', err);
    }
}
