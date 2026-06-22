const token = localStorage.getItem("token");
const usuarioArmazenado = localStorage.getItem("usuario");
const usuario = usuarioArmazenado ? JSON.parse(usuarioArmazenado) : null;

if (!token || !usuario || !usuario.id_usuario) {
    window.location.href = "/login-page";
}

function exibirMensagem(elemento, texto, sucesso) {
    elemento.textContent = texto;
    elemento.classList.toggle("mensagem-sucesso", sucesso);
    elemento.classList.toggle("mensagem-erro", !sucesso);
}

function adicionarCelula(linha, valor) {
    const celula = document.createElement("td");
    celula.textContent = valor ?? "-";
    linha.appendChild(celula);
}

function adicionarLinhaVazia(tbody, totalColunas, mensagem) {
    const linha = document.createElement("tr");
    const celula = document.createElement("td");
    celula.colSpan = totalColunas;
    celula.textContent = mensagem;
    linha.appendChild(celula);
    tbody.appendChild(linha);
}

async function carregarContas() {
    const tbody = document.querySelector("#tabelaContas tbody");

    try {
        const response = await fetch("/contas", {
            method: "GET",
            headers: {
                "Authorization": `Bearer ${token}`
            }
        });
        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.message || "Erro ao carregar contas.");
        }

        const contas = result.data.filter(
            conta => Number(conta.id_usuario) === Number(usuario.id_usuario)
        );

        tbody.innerHTML = "";

        if (contas.length === 0) {
            adicionarLinhaVazia(tbody, 4, "Nenhuma conta cadastrada.");
            return;
        }

        contas.forEach(conta => {
            const linha = document.createElement("tr");
            const saldo = Number(conta.saldo_atual).toLocaleString("pt-BR", {
                minimumFractionDigits: 2,
                maximumFractionDigits: 2
            });

            adicionarCelula(linha, conta.nome_conta);
            adicionarCelula(linha, conta.tipo_conta);
            adicionarCelula(linha, saldo);
            adicionarCelula(linha, conta.moeda);
            tbody.appendChild(linha);
        });
    } catch (error) {
        tbody.innerHTML = "";
        adicionarLinhaVazia(tbody, 4, error.message);
    }
}

async function carregarCategorias() {
    const tbody = document.querySelector("#tabelaCategorias tbody");

    try {
        const response = await fetch("/categorias", {
            method: "GET",
            headers: {
                "Authorization": `Bearer ${token}`
            }
        });
        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.message || "Erro ao carregar categorias.");
        }

        const categorias = result.data.filter(
            categoria => Number(categoria.id_usuario) === Number(usuario.id_usuario)
        );

        tbody.innerHTML = "";

        if (categorias.length === 0) {
            adicionarLinhaVazia(tbody, 4, "Nenhuma categoria cadastrada.");
            return;
        }

        categorias.forEach(categoria => {
            const linha = document.createElement("tr");
            adicionarCelula(linha, categoria.nome_categoria);
            adicionarCelula(linha, categoria.tipo);
            adicionarCelula(linha, categoria.cor);
            adicionarCelula(linha, categoria.icone);
            tbody.appendChild(linha);
        });
    } catch (error) {
        tbody.innerHTML = "";
        adicionarLinhaVazia(tbody, 4, error.message);
    }
}

const formConta = document.getElementById("formConta");
const mensagemConta = document.getElementById("mensagemConta");

formConta.addEventListener("submit", async function(event) {
    event.preventDefault();

    const novaConta = {
        id_usuario: usuario.id_usuario,
        nome_conta: document.getElementById("nomeConta").value.trim(),
        tipo_conta: document.getElementById("tipoConta").value,
        saldo_inicial: Number(document.getElementById("saldoInicial").value),
        moeda: document.getElementById("moeda").value.trim().toUpperCase()
    };

    try {
        const response = await fetch("/contas", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "Authorization": `Bearer ${token}`
            },
            body: JSON.stringify(novaConta)
        });
        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.message || "Erro ao cadastrar conta.");
        }

        exibirMensagem(mensagemConta, "Conta cadastrada com sucesso!", true);
        formConta.reset();
        await carregarContas();
    } catch (error) {
        exibirMensagem(mensagemConta, error.message, false);
    }
});

const formCategoria = document.getElementById("formCategoria");
const mensagemCategoria = document.getElementById("mensagemCategoria");

formCategoria.addEventListener("submit", async function(event) {
    event.preventDefault();

    const novaCategoria = {
        id_usuario: usuario.id_usuario,
        nome_categoria: document.getElementById("nomeCategoria").value.trim(),
        tipo: document.getElementById("tipoCategoria").value,
        cor: document.getElementById("corCategoria").value,
        icone: document.getElementById("iconeCategoria").value.trim()
    };

    try {
        const response = await fetch("/categorias", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "Authorization": `Bearer ${token}`
            },
            body: JSON.stringify(novaCategoria)
        });
        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.message || "Erro ao cadastrar categoria.");
        }

        exibirMensagem(mensagemCategoria, "Categoria cadastrada com sucesso!", true);
        formCategoria.reset();
        await carregarCategorias();
    } catch (error) {
        exibirMensagem(mensagemCategoria, error.message, false);
    }
});

async function baixarArquivoComToken(url, nomeArquivo) {
    const response = await fetch(url, {
        method: "GET",
        headers: {
            "Authorization": `Bearer ${token}`
        }
    });

    if (!response.ok) {
        const result = await response.json();
        alert(result.message || "Erro ao baixar arquivo.");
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

document.getElementById("btnExportarJson").addEventListener("click", function() {
    const tabela = document.getElementById("tabelaExportacao").value;
    baixarArquivoComToken(
        `/exportar-json/${tabela}`,
        `${tabela}.json`
    );
});

const formImportarJson = document.getElementById("formImportarJson");
const mensagemImportacao = document.getElementById("mensagemImportacao");

formImportarJson.addEventListener("submit", async function(event) {
    event.preventDefault();

    const tabela = document.getElementById("tabelaImportacao").value;
    const inputArquivo = document.getElementById("arquivoJson");
    const arquivo = inputArquivo.files[0];

    if (!arquivo) {
        exibirMensagem(
            mensagemImportacao,
            "Selecione um arquivo JSON.",
            false
        );
        return;
    }

    const formData = new FormData();
    formData.append("arquivo", arquivo);

    try {
        const response = await fetch(`/importar-json/${tabela}`, {
            method: "POST",
            headers: {
                "Authorization": `Bearer ${token}`
            },
            body: formData
        });
        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.message || "Erro ao importar JSON.");
        }

        exibirMensagem(
            mensagemImportacao,
            `${result.message} Total importado: ${result.total_importado}.`,
            true
        );
        formImportarJson.reset();
        await Promise.all([carregarContas(), carregarCategorias()]);
    } catch (error) {
        exibirMensagem(mensagemImportacao, error.message, false);
    }
});

document.getElementById("btnRelatorioPdf").addEventListener("click", function() {
    baixarArquivoComToken(
        "/relatorios/resumo-financeiro-pdf",
        "resumo_financeiro.pdf"
    );
});

document.getElementById("btnLogsXml").addEventListener("click", function() {
    baixarArquivoComToken(
        "/logs/exportar-xml",
        "logs_ninjafinance.xml"
    );
});

document.getElementById("btnSair").addEventListener("click", function() {
    localStorage.removeItem("token");
    localStorage.removeItem("usuario");
    window.location.href = "/login-page";
});

if (token && usuario && usuario.id_usuario) {
    carregarContas();
    carregarCategorias();
}
