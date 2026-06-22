const token = localStorage.getItem("token");

if (!token) {
    window.location.href = "/login-page";
}

async function carregarResumo() {
    const response = await fetch("/dashboard/resumo", {
        method: "GET",
        headers: {
            "Authorization": `Bearer ${token}`
        }
    });

    const result = await response.json();

    if (!response.ok) {
        console.error(result);
        return;
    }

    document.getElementById("saldoTotal").textContent =
        `R$ ${result.data.saldo_total.toFixed(2)}`;

    document.getElementById("totalReceitas").textContent =
        `R$ ${result.data.total_receitas.toFixed(2)}`;

    document.getElementById("totalDespesas").textContent =
        `R$ ${result.data.total_despesas.toFixed(2)}`;

    document.getElementById("quantidadeTransacoes").textContent =
        result.data.quantidade_transacoes;
}

async function carregarGraficoCategorias() {
    const response = await fetch("/dashboard/gastos-categoria", {
        method: "GET",
        headers: {
            "Authorization": `Bearer ${token}`
        }
    });

    const result = await response.json();

    if (!response.ok) {
        console.error(result);
        return;
    }

    const labels = result.data.map(item => item.categoria);
    const valores = result.data.map(item => item.total);

    new Chart(document.getElementById("graficoCategorias"), {
        type: "pie",
        data: {
            labels: labels,
            datasets: [{
                label: "Gastos por categoria",
                data: valores
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false
        }
    });
}

async function carregarGraficoMensal() {
    const response = await fetch("/dashboard/receitas-despesas-mensais", {
        method: "GET",
        headers: {
            "Authorization": `Bearer ${token}`
        }
    });

    const result = await response.json();

    if (!response.ok) {
        console.error(result);
        return;
    }

    const labels = result.data.map(item => `${item.mes}/${item.ano}`);
    const receitas = result.data.map(item => item.total_receitas);
    const despesas = result.data.map(item => item.total_despesas);

    new Chart(document.getElementById("graficoMensal"), {
        type: "bar",
        data: {
            labels: labels,
            datasets: [
                {
                    label: "Receitas",
                    data: receitas
                },
                {
                    label: "Despesas",
                    data: despesas
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false
        }
    });
}

async function baixarArquivoComToken(url, nomeArquivo) {
    const response = await fetch(url, {
        method: "GET",
        headers: {
            "Authorization": `Bearer ${token}`
        }
    });

    if (!response.ok) {
        const textoErro = await response.text();
        console.error(textoErro);
        alert("Erro ao baixar arquivo. Veja o console do navegador.");
        return;
    }

    const blob = await response.blob();
    const link = document.createElement("a");

    link.href = window.URL.createObjectURL(blob);
    link.download = nomeArquivo;
    document.body.appendChild(link);
    link.click();
    link.remove();

    window.URL.revokeObjectURL(link.href);
}

const btnRelatorioPdf = document.getElementById("btnRelatorioPdf");

if (btnRelatorioPdf) {
    btnRelatorioPdf.addEventListener("click", function() {
        baixarArquivoComToken(
            "/relatorios/resumo-financeiro-pdf",
            "resumo_financeiro.pdf"
        );
    });
}

const btnLogsXml = document.getElementById("btnLogsXml");

if (btnLogsXml) {
    btnLogsXml.addEventListener("click", function() {
        baixarArquivoComToken(
            "/logs/exportar-xml",
            "logs_ninjafinance.xml"
        );
    });
}

const btnSair = document.getElementById("btnSair");

if (btnSair) {
    btnSair.addEventListener("click", function() {
        localStorage.removeItem("token");
        localStorage.removeItem("usuario");
        window.location.href = "/login-page";
    });
}

if (token) {
    carregarResumo();
    carregarGraficoCategorias();
    carregarGraficoMensal();
}
