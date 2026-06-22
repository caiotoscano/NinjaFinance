CREATE DATABASE IF NOT EXISTS ninjafinance_db;
USE ninjafinance_db;
CREATE TABLE usuarios (
	id_usuario INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    senha_hash VARCHAR(255) NOT NULL,
    data_criacao DATETIME DEFAULT CURRENT_TIMESTAMP,
    ultimo_login DATETIME NULL,
    ativo BOOLEAN DEFAULT TRUE
);

CREATE TABLE contas (
	id_conta INT AUTO_INCREMENT PRIMARY KEY,
    id_usuario INT NOT NULL,
    nome_conta VARCHAR(100) NOT NULL,
    tipo_conta ENUM('Corrente', 'Poupanca', 'Dinheiro', 'Investimento', 'Outro') NOT NULL,
    saldo_inicial DECIMAL(10, 2) DEFAULT 0.00,
    saldo_atual DECIMAL(10, 2) DEFAULT 0.00,
    moeda VARCHAR(10) DEFAULT 'BRL',
    ativo BOOLEAN DEFAULT TRUE,
    data_criacao DATETIME DEFAULT CURRENT_TIMESTAMP,
    
    CONSTRAINT fk_contas_usuarios
		FOREIGN KEY (id_usuario)
        REFERENCES usuarios(id_usuario)
        ON DELETE CASCADE
        ON UPDATE CASCADE
	);
    
    CREATE TABLE categorias (
		id_categoria INT AUTO_INCREMENT PRIMARY KEY,
        id_usuario INT NOT NULL,
        nome_categoria VARCHAR(100) NOT NULL,
        tipo ENUM('Receita', 'Despesa') NOT NULL,
        cor VARCHAR(20),
        icone VARCHAR(50),
        ativa BOOLEAN DEFAULT TRUE,
        
        CONSTRAINT fk_categorias_usuarios
			FOREIGN KEY (id_usuario)
            REFERENCES usuarios(id_usuario)
            ON DELETE CASCADE
            ON UPDATE CASCADE
	);
    
    CREATE TABLE transacoes (
		id_transacao INT AUTO_INCREMENT PRIMARY KEY,
        id_usuario INT NOT NULL,
        id_conta INT NOT NULL,
        id_categoria INT NOT NULL,
        descricao VARCHAR(150) NOT NULL,
        tipo ENUM('Receita', 'Despesa', 'Transferencia') NOT NULL,
        valor DECIMAL(10, 2) NOT NULL,
        data_transacao DATE NOT NULL,
        forma_pagamento ENUM('Dinheiro', 'Pix', 'Debito', 'Credito', 'Boleto', 'Transferencia') NOT NULL,
        observacao TEXT,
        recorrente BOOLEAN DEFAULT FALSE,
        data_criacao DATETIME DEFAULT CURRENT_TIMESTAMP,
        
        CONSTRAINT fk_transacoes_usuarios
			FOREIGN KEY (id_usuario)
            REFERENCES usuarios(id_usuario)
            ON DELETE CASCADE
            ON UPDATE CASCADE,
		CONSTRAINT fk_transacoes_contas
			FOREIGN KEY (id_conta)
			REFERENCES contas(id_conta)
			ON DELETE RESTRICT
			ON UPDATE CASCADE,
		CONSTRAINT fk_transacoes_categorias
			FOREIGN KEY (id_categoria)
            REFERENCES categorias(id_categoria)
            ON DELETE RESTRICT
            ON UPDATE CASCADE
	);

	CREATE TABLE metas_financeiras (
    id_meta INT AUTO_INCREMENT PRIMARY KEY,
    id_usuario INT NOT NULL,
    nome_meta VARCHAR(100) NOT NULL,
    valor_objetivo DECIMAL(10,2) NOT NULL,
    valor_atual DECIMAL(10,2) DEFAULT 0.00,
    data_inicio DATE NOT NULL,
    data_limite DATE NOT NULL,
    status ENUM('Em andamento', 'Concluída', 'Cancelada') DEFAULT 'Em andamento',
    observacao TEXT,
    
    CONSTRAINT fk_metas_usuarios
		FOREIGN KEY (id_usuario)
        REFERENCES usuarios(id_usuario)
        ON DELETE CASCADE
        ON UPDATE CASCADE
	);
    
    CREATE TABLE cartoes_credito(
		id_cartao INT AUTO_INCREMENT PRIMARY KEY,
		id_usuario INT NOT NULL,
		id_conta_pagamento INT NOT NULL,
		nome_cartao VARCHAR(100) NOT NULL,
		limite_total DECIMAL(10,2) NOT NULL,
		limite_disponivel DECIMAL(10,2) NOT NULL,
		dia_fechamento INT NOT NULL,
		dia_vencimento INT NOT NULL,
		bandeira VARCHAR(50),
		ativo BOOLEAN DEFAULT TRUE,
    
		CONSTRAINT fk_cartoes_usuarios
			FOREIGN KEY (id_usuario)
			REFERENCES usuarios(id_usuario)
            ON DELETE CASCADE
            ON UPDATE CASCADE,
		CONSTRAINT fk_cartoes_contas
			FOREIGN KEY (id_conta_pagamento)
            REFERENCES contas(id_conta)
            ON DELETE RESTRICT
            ON UPDATE CASCADE
	);


	CREATE TABLE faturas_cartao (
		id_fatura INT AUTO_INCREMENT PRIMARY KEY,
        id_cartao INT NOT NULL,
        mes_referencia INT NOT NULL,
        ano_referencia INT NOT NULL,
        valor_total DECIMAL(10,2) DEFAULT 0.00,
        valor_pago DECIMAL(10,2) DEFAULT 0.00,
        data_vencimento DATE NOT NULL,
        data_pagamento DATE NULL,
        status ENUM('Aberta', 'Fechada', 'Paga', 'Atrasada') DEFAULT 'Aberta',
        
        CONSTRAINT fk_faturas_cartoes
			FOREIGN KEY (id_cartao)
            REFERENCES cartoes_credito(id_cartao)
            ON DELETE CASCADE
            ON UPDATE CASCADE
	);
		
	CREATE TABLE parcelas_transacao (
		id_parcela INT AUTO_INCREMENT PRIMARY KEY,
        id_transacao INT NOT NULL,
        id_fatura INT NULL,
        numero_parcela INT NOT NULL,
        total_parcelas INT NOT NULL,
        valor_parcela DECIMAL(10,2) NOT NULL,
        data_vencimento DATE NOT NULL,
        status ENUM('Pendente', 'Paga', 'Atrasada') DEFAULT 'Pendente',
        
		CONSTRAINT fk_parcelas_transacoes
			FOREIGN KEY (id_transacao)
            REFERENCES transacoes(id_transacao)
            ON DELETE CASCADE
            ON UPDATE CASCADE,
		CONSTRAINT fk_parcelas_faturas
			FOREIGN KEY (id_fatura)
            REFERENCES faturas_cartao(id_fatura)
            ON DELETE SET NULL
            ON UPDATE CASCADE
	);
    
    CREATE TABLE orcamentos_mensais (
		id_orcamento INT AUTO_INCREMENT PRIMARY KEY,
		id_usuario INT NOT NULL,
		id_categoria INT NOT NULL,
		mes INT NOT NULL,
		ano INT NOT NULL,
		valor_limite DECIMAL(10,2) NOT NULL,
		valor_utilizado DECIMAL(10,2) DEFAULT 0.00,
		status ENUM('Dentro do limite', 'Próximo do limite', 'Ultrapassado') DEFAULT 'Dentro do limite',
    
		CONSTRAINT fk_orcamentos_usuarios
			FOREIGN KEY (id_usuario)
			REFERENCES usuarios(id_usuario)
			ON DELETE CASCADE
			ON UPDATE CASCADE,
		CONSTRAINT fk_orcamentos_categorias
			FOREIGN KEY (id_categoria)
			REFERENCES categorias(id_categoria)
			ON DELETE CASCADE
			ON UPDATE CASCADE
	);
    
    CREATE TABLE anexos_transacao (
		id_anexo INT AUTO_INCREMENT PRIMARY KEY,
        id_transacao INT NOT NULL,
        nome_arquivo VARCHAR(255) NOT NULL,
        caminho_arquivo VARCHAR(255) NOT NULL,
        tipo_arquivo VARCHAR(50),
        data_upload DATETIME DEFAULT CURRENT_TIMESTAMP,
        
        CONSTRAINT fk_anexos_transacoes
			FOREIGN KEY (id_transacao)
            REFERENCES transacoes(id_transacao)
            ON DELETE CASCADE
            ON UPDATE CASCADE
    );
            
        
