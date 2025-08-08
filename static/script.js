async function loadPrices() {
    const res = await fetch('/api/prices');
    const tokens = await res.json();

    const tbody = document.querySelector("#token-table tbody");
    tbody.innerHTML = "";

    tokens.forEach(token => {
        const row = document.createElement("tr");
        row.innerHTML = `
            <td>${token.name}</td>
            <td>$${token.current_price.toFixed(2)}</td>
            <td>$${token.buy_price}</td>
            <td>${token.amount}</td>
            <td style="color:${token.profit >= 0 ? 'green' : 'red'};">
                $${token.profit.toFixed(2)}
            </td>
        `;
        tbody.appendChild(row);
    });
}

// 每30秒更新一次
loadPrices();
setInterval(loadPrices, 30000);
