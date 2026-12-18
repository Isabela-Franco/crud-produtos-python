const API_URL = "https://gerenciador-de-produtos-api-hm5f.onrender.com";

let modoEdicao = false;

async function listarProdutos() {

    const resposta = await fetch(`${API_URL}/produtos`);
    const produtos = await resposta.json();
    console.log(produtos);

    const listaProdutos = document.getElementById("lista-produtos");
    listaProdutos.innerHTML = "";

    produtos.forEach(produto => {
        const linha = document.createElement("tr");

    const codigo = document.createElement("td");
    codigo.textContent = produto.codigo;

    const nome = document.createElement("td");
    nome.textContent = produto.nome;

    const quantidade = document.createElement("td");
    quantidade.textContent = produto.quantidade;

    const valor = document.createElement("td");
    valor.textContent = produto.valor;

    linha.appendChild(codigo);
    linha.appendChild(nome);
    linha.appendChild(quantidade);
    linha.appendChild(valor);

    const acoes = document.createElement("td");

    const botaoEditar = document.createElement("button");
    botaoEditar.textContent = "Editar";
    botaoEditar.classList.add("btn-editar");

    acoes.appendChild(botaoEditar);
    botaoEditar.addEventListener("click", function() {
        editarProduto(produto);
    });

    const botaoExcluir = document.createElement("button");
    botaoExcluir.textContent = "Excluir";
    botaoExcluir.classList.add("btn-excluir");
    
    acoes.appendChild(botaoExcluir);
    botaoExcluir.textContent = "Excluir";

    botaoExcluir.addEventListener("click", async function() {
        excluirProduto(produto.codigo);
    });

    linha.appendChild(acoes);

    listaProdutos.appendChild(linha);

});
}

listarProdutos();

const formulario = document.getElementById("form-produto");

formulario.addEventListener("submit", async function(event) {

    event.preventDefault();

    const produto = {
        codigo: document.getElementById("codigo").value,
        nome: document.getElementById("nome").value,
        quantidade: Number(document.getElementById("quantidade").value),
        valor: Number(document.getElementById("valor").value)
    }

    const resposta = await fetch(`${API_URL}/produtos`, {
    method: "POST",
    headers: {
        "Content-Type": "application/json"
    },
    body: JSON.stringify(produto)
});

    if (!resposta.ok) {
    const erro = await resposta.json();

    console.log("Status:", resposta.status);
    console.log("Erro:", erro);

    alert(JSON.stringify(erro));

    return;
}
    alert("Produto cadastrado com sucesso");
    formulario.reset();
    listarProdutos();

    if (modoEdicao) {
        resposta = await fetch(`${API_URL}/produtos/${produto.codigo}`, {
            method: "PUT",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(produto)
        });
    } else {

    resposta = await fetch(`${API_URL}/produtos`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(produto)
    });
}

    if (!resposta.ok) {
        const erro = await resposta.json();
        alert(erro.detail);
        return;
    }
    if (modoEdicao) {
        alert("Produto atualizado com sucesso!");
        modoEdicao = false;
    } else {
        alert("Produto cadastrado com sucesso!");
    }

    formulario.reset();
    modoEdicao = false;
    listarProdutos();

});

async function excluirProduto(codigo) {
    const resposta = await fetch(`${API_URL}/produtos/${codigo}`, {
        method: "DELETE"
    });

    if (!resposta.ok) {
        const erro = await resposta.json();
        alert(erro.detail);
        return;
    }

    alert("Produto excluído com sucesso!");
    listarProdutos();

}

function editarProduto(produto) {
    modoEdicao = true;

    document.getElementById("codigo").value = produto.codigo;
    document.getElementById("nome").value = produto.nome;
    document.getElementById("quantidade").value = produto.quantidade;
    document.getElementById("valor").value = produto.valor;

}
