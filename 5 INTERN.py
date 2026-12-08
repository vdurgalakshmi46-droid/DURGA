<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>MiniStore | Capstone Project</title>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; font-family: system-ui, sans-serif; }
    body { background: #f8fafc; color: #0f172a; }
    .container { max-width: 900px; margin: 0 auto; padding: 1rem; }

    header { background: #fff; border-bottom: 1px solid #e2e8f0; }
    .nav { display: flex; justify-content: space-between; align-items: center; }
    .logo { font-weight: 800; font-size: 1.25rem; text-decoration: none; color: #2563eb; }
    .links { display: flex; gap: 1.25rem; }
    .links a { text-decoration: none; color: #334155; font-weight: 500; }

    .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 1rem; margin-top: 1.5rem; }
    .card { background: #fff; border: 1px solid #e2e8f0; border-radius: 8px; padding: 1rem; display: flex; flex-direction: column; gap: 0.6rem; }
    .card svg { width: 100%; height: 120px; border-radius: 6px; background: #eff6ff; }
    button { background: #2563eb; color: #fff; border: none; padding: 0.55rem 0.9rem; border-radius: 6px; cursor: pointer; font-weight: 600; }
    button:hover { background: #1d4ed8; }
    button.danger { background: #ef4444; }
    .cart-row { display: flex; justify-content: space-between; align-items: center; background: #fff; padding: 0.85rem; border: 1px solid #e2e8f0; border-radius: 6px; margin-top: 0.75rem; }
  </style>
</head>
<body>
  <header>
    <nav class="container nav">
      <a href="#/" class="logo">MiniStore</a>
      <div class="links">
        <a href="#/">Catalog</a>
        <a href="#/cart">Cart (<span id="cart-count">0</span>)</a>
      </div>
    </nav>
  </header>

  <main id="app" class="container"></main>

  <script>
    // 1. DATA & OPTIMIZED SVG ASSETS
    const products = [
      { id: 1, name: 'Wireless Headphones', price: 2499, color: '#3b82f6' },
      { id: 2, name: 'Mechanical Keyboard', price: 4999, color: '#10b981' },
      { id: 3, name: 'Smart Watch', price: 3499, color: '#8b5cf6' }
    ];

    const getSvg = (color, label) => `
      <svg viewBox="0 0 200 100" xmlns="http://www.w3.org/2000/svg">
        <rect width="200" height="100" fill="${color}" opacity="0.15"/>
        <text x="50%" y="54%" dominant-baseline="middle" text-anchor="middle" fill="${color}" font-size="14" font-weight="bold">${label}</text>
      </svg>`;

    // 2. STATE & LOCALSTORAGE
    let cart = JSON.parse(localStorage.getItem('capstone_cart')) || [];

    function saveCart() {
      localStorage.setItem('capstone_cart', JSON.stringify(cart));
      document.getElementById('cart-count').textContent = cart.length;
    }

    function addToCart(id) {
      const item = products.find(p => p.id === id);
      if (item) {
        cart.push(item);
        saveCart();
      }
    }

    function removeFromCart(index) {
      cart.splice(index, 1);
      saveCart();
      router();
    }

    // 3. VIEW COMPONENTS
    function CatalogView() {
      return `
        <h2>Product Catalog</h2>
        <div class="grid">
          ${products.map(p => `
            <article class="card">
              ${getSvg(p.color, p.name)}
              <h3>${p.name}</h3>
              <p><strong>₹${p.price.toLocaleString('en-IN')}</strong></p>
              <button onclick="addToCart(${p.id})">Add to Cart</button>
            </article>
          `).join('')}
        </div>`;
    }

    function CartView() {
      const total = cart.reduce((sum, item) => sum + item.price, 0);
      if (!cart.length) return `<h2>Your Cart</h2><p style="margin-top:1rem">Cart is empty. <a href="#/">Browse products</a></p>`;

      return `
        <h2>Your Cart</h2>
        ${cart.map((item, i) => `
          <div class="cart-row">
            <span>${item.name} — <strong>₹${item.price.toLocaleString('en-IN')}</strong></span>
            <button class="danger" onclick="removeFromCart(${i})">Remove</button>
          </div>
        `).join('')}
        <h3 style="margin-top:1.25rem">Total: ₹${total.toLocaleString('en-IN')}</h3>`;
    }

    // 4. CLIENT-SIDE ROUTER
    function router() {
      const route = window.location.hash || '#/';
      document.getElementById('app').innerHTML = route === '#/cart' ? CartView() : CatalogView();
    }

    window.addEventListener('hashchange', router);
    window.addEventListener('load', () => {
      saveCart();
      router();
    });
  </script>
</body>
</html>