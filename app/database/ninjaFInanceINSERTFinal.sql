CREATE DATABASE IF NOT EXISTS ninjafinance_db;
USE ninjafinance_db;

INSERT INTO usuarios (nome, email, senha_hash, ativo)
VALUES
('Caio Toscano', 'caio@email.com', '$2b$12$senha_hash_exemplo_para_testes', TRUE);

INSERT INTO contas (id_usuario, nome_conta, tipo_conta, saldo_inicial, saldo_atual, moeda, ativo)
VALUES
(1, 'Nubank', 'Corrente', 1500.00, 1500.00, 'BRL', TRUE),
(1, 'Carteira', 'Dinheiro', 300.00, 300.00, 'BRL', TRUE),
(1, 'Investimentos', 'Investimento', 2500.00, 2500.00, 'BRL', TRUE);

INSERT INTO categorias (id_usuario, nome_categoria, tipo, cor, icone, ativa)
VALUES
(1, 'Salário', 'Receita', '#22C55E', 'wallet', TRUE),
(1, 'Freelance', 'Receita', '#16A34A', 'briefcase', TRUE),
(1, 'Alimentação', 'Despesa', '#EF4444', 'utensils', TRUE),
(1, 'Transporte', 'Despesa', '#F97316', 'car', TRUE),
(1, 'Moradia', 'Despesa', '#6366F1', 'home', TRUE),
(1, 'Lazer', 'Despesa', '#EC4899', 'gamepad', TRUE),
(1, 'Educação', 'Despesa', '#0EA5E9', 'book', TRUE),
(1, 'Saúde', 'Despesa', '#14B8A6', 'heart', TRUE);

INSERT INTO transacoes (
    id_usuario,
    id_conta,
    id_categoria,
    descricao,
    tipo,
    valor,
    data_transacao,
    forma_pagamento,
    observacao,
    recorrente
)
VALUES
(1, 1, 1, 'Recebimento de salário', 'Receita', 3500.00, '2026-06-01', 'Transferencia', 'Salário mensal', TRUE),
(1, 1, 2, 'Projeto freelance', 'Receita', 800.00, '2026-06-05', 'Pix', 'Pagamento extra', FALSE),
(1, 1, 3, 'Compra no mercado', 'Despesa', 250.75, '2026-06-06', 'Pix', 'Compra semanal', FALSE),
(1, 1, 4, 'Uber', 'Despesa', 42.90, '2026-06-07', 'Credito', 'Transporte urbano', FALSE),
(1, 1, 5, 'Aluguel', 'Despesa', 1200.00, '2026-06-08', 'Boleto', 'Moradia mensal', TRUE),
(1, 2, 6, 'Cinema', 'Despesa', 65.00, '2026-06-09', 'Dinheiro', 'Lazer fim de semana', FALSE),
(1, 1, 7, 'Curso online', 'Despesa', 149.90, '2026-06-10', 'Credito', 'Educação', FALSE),
(1, 1, 8, 'Farmácia', 'Despesa', 88.30, '2026-06-11', 'Debito', 'Medicamentos', FALSE),
(1, 1, 3, 'Restaurante', 'Despesa', 95.50, '2026-06-12', 'Pix', 'Almoço', FALSE),
(1, 1, 4, 'Combustível', 'Despesa', 180.00, '2026-06-13', 'Debito', 'Abastecimento', FALSE),
(1, 3, 1, 'Aporte mensal', 'Receita', 500.00, '2026-06-14', 'Transferencia', 'Investimento mensal', TRUE),
(1, 1, 6, 'Assinatura streaming', 'Despesa', 39.90, '2026-06-15', 'Credito', 'Assinatura mensal', TRUE),
(1, 1, 3, 'Padaria', 'Despesa', 28.50, '2026-06-16', 'Pix', 'Café da manhã', FALSE),
(1, 2, 4, 'Estacionamento', 'Despesa', 20.00, '2026-06-17', 'Dinheiro', 'Centro', FALSE),
(1, 1, 7, 'Livro técnico', 'Despesa', 110.00, '2026-06-18', 'Credito', 'Estudo', FALSE);

INSERT INTO anexos_transacao (
    id_transacao,
    nome_arquivo,
    caminho_arquivo,
    tipo_arquivo
)
VALUES
(3, 'comprovante_mercado.pdf', 'app/static/uploads/comprovante_mercado.pdf', 'application/pdf'),
(7, 'comprovante_curso.png', 'app/static/uploads/comprovante_curso.png', 'image/png');