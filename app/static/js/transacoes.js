const token = localStorage.getItem("token");
let transacoesCache = [];

if (!token) {
    window.location.href = "/login-page";
}

async function carregarTransacoes() {
    try {
        const response = await fetch("/transacoes", {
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

        transacoesCache = result.data;
        aplicarFiltros();

    } catch (error) {
        console.error("Erro ao carregar transações:", error);
    }
}

async function carregarContas() {
    const selectConta = document.getElementById("selectConta");

    try {
        const response = await fetch("/contas", {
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

        selectConta.innerHTML = '<option value="">Selecione uma conta</option>';

        result.data.forEach(conta => {
            const option = document.createElement("option");
            option.value = conta.id_conta;
            option.textContent = conta.nome_conta;
            selectConta.appendChild(option);
        });
    } catch (error) {
        console.error("Erro ao carregar contas:", error);
    }
}

async function carregarCategorias() {
    const selectCategoria = document.getElementById("selectCategoria");
    const filtroCategoria = document.getElementById("filtroCategoria");

    try {
        const response = await fetch("/categorias", {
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

        selectCategoria.innerHTML = '<option value="">Selecione uma categoria</option>';
        filtroCategoria.innerHTML = '<option value="">Todas</option>';

        result.data.forEach(categoria => {
            const option = document.createElement("option");
            option.value = categoria.id_categoria;
            option.textContent = categoria.nome_categoria;
            selectCategoria.appendChild(option);

            const optionFiltro = document.createElement("option");
            optionFiltro.value = categoria.id_categoria;
            optionFiltro.textContent = categoria.nome_categoria;
            optionFiltro.dataset.nomeCategoria = categoria.nome_categoria;
            filtroCategoria.appendChild(optionFiltro);
        });
    } catch (error) {
        console.error("Erro ao carregar categorias:", error);
    }
}

function adicionarCelula(linha, valor) {
    const celula = document.createElement("td");
    celula.textContent = valor ?? "-";
    linha.appendChild(celula);
}

function renderizarTransacoes(transacoes) {
    const tbody = document.querySelector("#tabelaTransacoes tbody");
    tbody.innerHTML = "";

    if (transacoes.length === 0) {
        const linha = document.createElement("tr");
        const celula = document.createElement("td");
        celula.colSpan = 6;
        celula.textContent = "Nenhuma transação encontrada.";
        linha.appendChild(celula);
        tbody.appendChild(linha);
        return;
    }

    transacoes.forEach(transacao => {
        const linha = document.createElement("tr");
        adicionarCelula(linha, transacao.id_transacao);
        adicionarCelula(linha, formatarData(transacao.data_transacao));
        adicionarCelula(linha, transacao.descricao);
        adicionarCelula(linha, transacao.nome_categoria);
        adicionarCelula(linha, transacao.tipo);
        adicionarCelula(linha, formatarMoeda(transacao.valor));
        tbody.appendChild(linha);
    });
}

function filtrarTransacoes(transacoes, descricao, tipo, idCategoria, nomeCategoria) {
    const busca = descricao.trim().toLowerCase();
    const nomeCategoriaNormalizado = nomeCategoria.trim().toLowerCase();

    return transacoes.filter(transacao => {
        const descricaoTransacao = String(transacao.descricao || "").toLowerCase();
        const tipoTransacao = String(transacao.tipo || "");
        const nomeTransacao = String(transacao.nome_categoria || "").toLowerCase();

        const correspondeDescricao = !busca || descricaoTransacao.includes(busca);
        const correspondeTipo = !tipo || tipoTransacao === tipo;
        const correspondeCategoria = (
            !idCategoria
            || String(transacao.id_categoria) === String(idCategoria)
            || nomeTransacao === nomeCategoriaNormalizado
        );

        return correspondeDescricao && correspondeTipo && correspondeCategoria;
    });
}

function aplicarFiltros() {
    const descricao = document.getElementById("buscaDescricao").value;
    const tipo = document.getElementById("filtroTipo").value;
    const filtroCategoria = document.getElementById("filtroCategoria");
    const idCategoria = filtroCategoria.value;
    const optionSelecionada = filtroCategoria.options[filtroCategoria.selectedIndex];
    const nomeCategoria = optionSelecionada
        ? optionSelecionada.dataset.nomeCategoria || ""
        : "";

    const transacoesFiltradas = filtrarTransacoes(
        transacoesCache,
        descricao,
        tipo,
        idCategoria,
        nomeCategoria
    );

    renderizarTransacoes(transacoesFiltradas);
}

function formatarMoeda(valor) {
    return Number(valor).toLocaleString("pt-BR", {
        style: "currency",
        currency: "BRL"
    });
}

function formatarData(data) {
    if (!data) {
        return "-";
    }

    const textoData = String(data).trim();
    const formatoIso = textoData.match(/^(\d{4})-(\d{2})-(\d{2})/);

    if (formatoIso) {
        const [, ano, mes, dia] = formatoIso;
        return `${dia}/${mes}/${ano}`;
    }

    const dataConvertida = new Date(textoData);

    if (Number.isNaN(dataConvertida.getTime())) {
        return "-";
    }

    const dia = String(dataConvertida.getUTCDate()).padStart(2, "0");
    const mes = String(dataConvertida.getUTCMonth() + 1).padStart(2, "0");
    const ano = dataConvertida.getUTCFullYear();

    return `${dia}/${mes}/${ano}`;
}

const btnNovaTransacao = document.getElementById("btnNovaTransacao");
const formTransacao = document.getElementById("formTransacao");
const btnSalvarTransacao = document.getElementById("btnSalvarTransacao");
const buscaDescricao = document.getElementById("buscaDescricao");
const filtroTipo = document.getElementById("filtroTipo");
const filtroCategoria = document.getElementById("filtroCategoria");
const btnLimparFiltros = document.getElementById("btnLimparFiltros");

buscaDescricao.addEventListener("input", aplicarFiltros);
filtroTipo.addEventListener("change", aplicarFiltros);
filtroCategoria.addEventListener("change", aplicarFiltros);

btnLimparFiltros.addEventListener("click", function() {
    buscaDescricao.value = "";
    filtroTipo.value = "";
    filtroCategoria.value = "";
    aplicarFiltros();
});

if (btnNovaTransacao) {
    btnNovaTransacao.addEventListener("click", function() {
        formTransacao.style.display =
            formTransacao.style.display === "none" ? "block" : "none";
    });
}

if (btnSalvarTransacao) {
    btnSalvarTransacao.addEventListener("click", async function() {
        const usuario = JSON.parse(localStorage.getItem("usuario"));
        const idConta = Number(document.getElementById("selectConta").value);
        const idCategoria = Number(document.getElementById("selectCategoria").value);

        if (!idConta || !idCategoria) {
            alert("Selecione uma conta e uma categoria.");
            return;
        }

        const novaTransacao = {
            id_usuario: usuario.id_usuario,
            id_conta: idConta,
            id_categoria: idCategoria,
            descricao: document.getElementById("descricao").value,
            tipo: document.getElementById("tipo").value,
            valor: Number(document.getElementById("valor").value),
            data_transacao: document.getElementById("dataTransacao").value,
            forma_pagamento: document.getElementById("formaPagamento").value,
            observacao: "Criado pelo frontend",
            recorrente: false
        };

        const response = await fetch("/transacoes", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "Authorization": `Bearer ${token}`
            },
            body: JSON.stringify(novaTransacao)
        });

        const result = await response.json();

        if (!response.ok) {
            alert(result.message || "Erro ao cadastrar transação.");
            return;
        }

        alert("Transação cadastrada com sucesso!");

        formTransacao.style.display = "none";

        carregarTransacoes();
    });
}

const btnEnviarAnexo = document.getElementById("btnEnviarAnexo");
const mensagemAnexo = document.getElementById("mensagemAnexo");

btnEnviarAnexo.addEventListener("click", async function() {
    const idTransacao = Number(document.getElementById("idTransacaoAnexo").value);
    const inputArquivo = document.getElementById("arquivoAnexo");
    const arquivo = inputArquivo.files[0];

    if (!idTransacao || !arquivo) {
        mensagemAnexo.textContent = "Informe a transação e selecione um arquivo.";
        mensagemAnexo.className = "mensagem mensagem-erro";
        return;
    }

    const formData = new FormData();
    formData.append("arquivo", arquivo);

    try {
        const response = await fetch(`/anexos/transacao/${idTransacao}`, {
            method: "POST",
            headers: {
                "Authorization": `Bearer ${token}`
            },
            body: formData
        });
        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.message || "Erro ao enviar anexo.");
        }

        mensagemAnexo.textContent = result.data.mensagem;
        mensagemAnexo.className = "mensagem mensagem-sucesso";
        inputArquivo.value = "";
    } catch (error) {
        mensagemAnexo.textContent = error.message;
        mensagemAnexo.className = "mensagem mensagem-erro";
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
    link.click();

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
    carregarTransacoes();
    carregarContas();
    carregarCategorias();
}
