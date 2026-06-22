const loginForm = document.getElementById("loginForm");
const mensagemErro = document.getElementById("mensagemErro");

loginForm.addEventListener("submit", async function(event) {
    event.preventDefault();
    const email = document.getElementById("email").value;
    const senha = document.getElementById("senha").value;

    try {
        const response = await fetch("/auth/login", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                email: email,
                senha: senha
            })
        });
        const result = await response.json();
        if (!response.ok) {
            mensagemErro.textContent = result.message || "Erro ao fazer login.";
            return;
        }
        localStorage.setItem("token", result.data.token);
        localStorage.setItem("usuario", JSON.stringify(result.data.usuario));
        window.location.href = "/dashboard-page";
    } catch (error) {
        mensagemErro.textContent = "Erro de conexão com o servidor.";
    }
});