    document.addEventListener('DOMContentLoaded', () => {
        const API_URL = 'http://localhost:5000';
        const productContainer = document.getElementById('product-container');
        const form = document.getElementById('add-product-form');

        // Função para carregar e exibir produtos
        function loadProducts() {
            fetch(`${API_URL}/produtos`)
                .then(response => response.json())
                .then(products => {
                    productContainer.innerHTML = '';
                    products.forEach(product => {
                        const productDiv = document.createElement('div');
                        productDiv.className = 'product-card';
                        productDiv.innerHTML = `
                            <div class="product-title">${product.nome}</div>
                            <div class="product-price">R$ ${Number(product.preco).toFixed(2)}</div>
                            <div class="product-id">ID: ${product.id}</div>
                        `;
                        productContainer.appendChild(productDiv);
                    });
                })
                .catch(error => console.error('Erro ao carregar produtos:', error));
        }

        // Função para atualizar estatísticas
        function updateStats() {
            // Produto mais caro
            fetch(`${API_URL}/produtos/mais-caro`)
                .then(response => response.json())
                .then(product => {
                    if (product) {
                        document.getElementById('mais-caro').textContent = 
                            `${product.nome} - R$ ${Number(product.preco).toFixed(2)}`;
                    }
                });

            // Produto mais barato
            fetch(`${API_URL}/produtos/mais-barato`)
                .then(response => response.json())
                .then(product => {
                    if (product) {
                        document.getElementById('mais-barato').textContent = 
                            `${product.nome} - R$ ${Number(product.preco).toFixed(2)}`;
                    }
                });

            // Média de preços
            fetch(`${API_URL}/produtos/media`)
                .then(response => response.json())
                .then(data => {
                    document.getElementById('media').textContent = 
                        `R$ ${Number(data.media).toFixed(2)}`;
                });
        }

        // Manipular envio do formulário
        form.addEventListener('submit', (e) => {
            e.preventDefault();
            const productData = {
                id: parseInt(document.getElementById('id').value),
                nome: document.getElementById('nome').value,
                preco: parseFloat(document.getElementById('preco').value)
            };

            fetch(`${API_URL}/produtos`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(productData)
            })
            .then(response => response.json())
            .then(() => {
                form.reset();
                loadProducts();
                updateStats();
            })
            .catch(error => console.error('Erro ao adicionar produto:', error));
        });

        // Carregar dados iniciais
        loadProducts();
        updateStats();
    });