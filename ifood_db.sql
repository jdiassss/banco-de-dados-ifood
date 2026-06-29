-- =============================================================
--  SISTEMA DE DELIVERY DE COMIDA — iFood (inspirado)
--  Banco de Dados: ifood_db
--  Disciplina: Banco de Dados — UNIVALI / POLITÉCNICA / NEI
--  Prof. Maurício Pasetto de Freitas, MSc.
-- =============================================================

-- Garante um início limpo
DROP DATABASE IF EXISTS ifood_db;
CREATE DATABASE ifood_db
    DEFAULT CHARACTER SET utf8mb4
    DEFAULT COLLATE utf8mb4_unicode_ci;

USE ifood_db;

-- =============================================================
-- TABELA: cliente
-- Armazena os dados dos usuários que realizam pedidos.
-- =============================================================
CREATE TABLE cliente (
    id_cliente    INT           NOT NULL AUTO_INCREMENT,
    nome          VARCHAR(100)  NOT NULL,
    email         VARCHAR(150)  NOT NULL UNIQUE,
    telefone      VARCHAR(20)   NOT NULL,
    cpf           CHAR(14)      NOT NULL UNIQUE,          -- formato: 000.000.000-00
    data_cadastro DATETIME      NOT NULL DEFAULT CURRENT_TIMESTAMP,
    ativo         TINYINT(1)    NOT NULL DEFAULT 1,
    PRIMARY KEY (id_cliente)
) ENGINE=InnoDB COMMENT='Clientes cadastrados na plataforma';

-- =============================================================
-- TABELA: endereco
-- Endereços vinculados a clientes (um cliente pode ter vários).
-- =============================================================
CREATE TABLE endereco (
    id_endereco  INT          NOT NULL AUTO_INCREMENT,
    id_cliente   INT          NOT NULL,
    logradouro   VARCHAR(150) NOT NULL,
    numero       VARCHAR(10)  NOT NULL,
    complemento  VARCHAR(60)  NULL,
    bairro       VARCHAR(80)  NOT NULL,
    cidade       VARCHAR(80)  NOT NULL,
    estado       CHAR(2)      NOT NULL DEFAULT 'SC',
    cep          CHAR(9)      NOT NULL,                   -- formato: 00000-000
    principal    TINYINT(1)   NOT NULL DEFAULT 0,
    PRIMARY KEY (id_endereco),
    CONSTRAINT fk_endereco_cliente
        FOREIGN KEY (id_cliente) REFERENCES cliente (id_cliente)
        ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB COMMENT='Endereços de entrega dos clientes';

-- =============================================================
-- TABELA: restaurante
-- Estabelecimentos parceiros cadastrados na plataforma.
-- =============================================================
CREATE TABLE restaurante (
    id_restaurante   INT            NOT NULL AUTO_INCREMENT,
    nome             VARCHAR(120)   NOT NULL,
    cnpj             CHAR(18)       NOT NULL UNIQUE,      -- formato: 00.000.000/0000-00
    telefone         VARCHAR(20)    NOT NULL,
    email            VARCHAR(150)   NOT NULL,
    categoria        VARCHAR(60)    NOT NULL,             -- Ex.: Italiana, Japonesa, Lanches
    taxa_entrega     DECIMAL(6,2)   NOT NULL DEFAULT 0.00,
    tempo_entrega_min INT           NOT NULL DEFAULT 30,  -- minutos estimados
    nota_media       DECIMAL(3,2)   NOT NULL DEFAULT 0.00,
    ativo            TINYINT(1)     NOT NULL DEFAULT 1,
    PRIMARY KEY (id_restaurante)
) ENGINE=InnoDB COMMENT='Restaurantes parceiros da plataforma';

-- =============================================================
-- TABELA: produto
-- Itens do cardápio de cada restaurante.
-- =============================================================
CREATE TABLE produto (
    id_produto     INT            NOT NULL AUTO_INCREMENT,
    id_restaurante INT            NOT NULL,
    nome           VARCHAR(120)   NOT NULL,
    descricao      TEXT           NULL,
    preco          DECIMAL(8,2)   NOT NULL,
    categoria      VARCHAR(60)    NOT NULL,               -- Ex.: Prato Principal, Bebida, Sobremesa
    disponivel     TINYINT(1)     NOT NULL DEFAULT 1,
    PRIMARY KEY (id_produto),
    CONSTRAINT fk_produto_restaurante
        FOREIGN KEY (id_restaurante) REFERENCES restaurante (id_restaurante)
        ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB COMMENT='Cardápio dos restaurantes';

-- =============================================================
-- TABELA: entregador
-- Profissionais responsáveis pelas entregas.
-- =============================================================
CREATE TABLE entregador (
    id_entregador INT          NOT NULL AUTO_INCREMENT,
    nome          VARCHAR(100) NOT NULL,
    cpf           CHAR(14)     NOT NULL UNIQUE,
    telefone      VARCHAR(20)  NOT NULL,
    veiculo       VARCHAR(60)  NOT NULL,                  -- Ex.: Moto, Bicicleta, Carro
    placa         VARCHAR(10)  NULL,
    disponivel    TINYINT(1)   NOT NULL DEFAULT 1,
    PRIMARY KEY (id_entregador)
) ENGINE=InnoDB COMMENT='Entregadores parceiros da plataforma';

-- =============================================================
-- TABELA: pedido
-- Registro central de cada pedido realizado na plataforma.
-- =============================================================
CREATE TABLE pedido (
    id_pedido      INT            NOT NULL AUTO_INCREMENT,
    id_cliente     INT            NOT NULL,
    id_restaurante INT            NOT NULL,
    id_endereco    INT            NOT NULL,
    id_entregador  INT            NULL,                   -- atribuído após confirmação
    status         ENUM(
                       'PENDENTE',
                       'CONFIRMADO',
                       'EM_PREPARO',
                       'EM_ENTREGA',
                       'ENTREGUE',
                       'CANCELADO'
                   )              NOT NULL DEFAULT 'PENDENTE',
    data_pedido    DATETIME       NOT NULL DEFAULT CURRENT_TIMESTAMP,
    data_entrega   DATETIME       NULL,
    subtotal       DECIMAL(10,2)  NOT NULL DEFAULT 0.00,
    taxa_entrega   DECIMAL(6,2)   NOT NULL DEFAULT 0.00,
    total          DECIMAL(10,2)  NOT NULL DEFAULT 0.00,
    observacao     TEXT           NULL,
    PRIMARY KEY (id_pedido),
    CONSTRAINT fk_pedido_cliente
        FOREIGN KEY (id_cliente)     REFERENCES cliente     (id_cliente)
        ON DELETE RESTRICT ON UPDATE CASCADE,
    CONSTRAINT fk_pedido_restaurante
        FOREIGN KEY (id_restaurante) REFERENCES restaurante (id_restaurante)
        ON DELETE RESTRICT ON UPDATE CASCADE,
    CONSTRAINT fk_pedido_endereco
        FOREIGN KEY (id_endereco)    REFERENCES endereco    (id_endereco)
        ON DELETE RESTRICT ON UPDATE CASCADE,
    CONSTRAINT fk_pedido_entregador
        FOREIGN KEY (id_entregador)  REFERENCES entregador  (id_entregador)
        ON DELETE SET NULL ON UPDATE CASCADE
) ENGINE=InnoDB COMMENT='Pedidos realizados pelos clientes';

-- =============================================================
-- TABELA: item_pedido
-- Detalhe dos produtos incluídos em cada pedido (tabela associativa).
-- =============================================================
CREATE TABLE item_pedido (
    id_item        INT            NOT NULL AUTO_INCREMENT,
    id_pedido      INT            NOT NULL,
    id_produto     INT            NOT NULL,
    quantidade     INT            NOT NULL DEFAULT 1,
    preco_unitario DECIMAL(8,2)   NOT NULL,               -- preço no momento da compra
    subtotal       DECIMAL(10,2)  NOT NULL,               -- quantidade * preco_unitario
    observacao     VARCHAR(200)   NULL,
    PRIMARY KEY (id_item),
    CONSTRAINT fk_item_pedido
        FOREIGN KEY (id_pedido)  REFERENCES pedido  (id_pedido)
        ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT fk_item_produto
        FOREIGN KEY (id_produto) REFERENCES produto (id_produto)
        ON DELETE RESTRICT ON UPDATE CASCADE
) ENGINE=InnoDB COMMENT='Itens que compõem cada pedido';

-- =============================================================
-- TABELA: avaliacao
-- Avaliações feitas pelo cliente após receber o pedido.
-- =============================================================
CREATE TABLE avaliacao (
    id_avaliacao   INT          NOT NULL AUTO_INCREMENT,
    id_pedido      INT          NOT NULL UNIQUE,          -- 1 avaliação por pedido
    id_cliente     INT          NOT NULL,
    id_restaurante INT          NOT NULL,
    nota_comida    TINYINT      NOT NULL CHECK (nota_comida    BETWEEN 1 AND 5),
    nota_entrega   TINYINT      NOT NULL CHECK (nota_entrega   BETWEEN 1 AND 5),
    comentario     TEXT         NULL,
    data_avaliacao DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id_avaliacao),
    CONSTRAINT fk_aval_pedido
        FOREIGN KEY (id_pedido)      REFERENCES pedido      (id_pedido)
        ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT fk_aval_cliente
        FOREIGN KEY (id_cliente)     REFERENCES cliente     (id_cliente)
        ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT fk_aval_restaurante
        FOREIGN KEY (id_restaurante) REFERENCES restaurante (id_restaurante)
        ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB COMMENT='Avaliações dos pedidos pelos clientes';

-- =============================================================
-- TABELA: pagamento
-- Registra a forma e confirmação de pagamento de cada pedido.
-- =============================================================
CREATE TABLE pagamento (
    id_pagamento     INT           NOT NULL AUTO_INCREMENT,
    id_pedido        INT           NOT NULL UNIQUE,
    forma_pagamento  ENUM('PIX','CARTAO_CREDITO','CARTAO_DEBITO','DINHEIRO','VALE_REFEICAO')
                                   NOT NULL,
    status_pagamento ENUM('AGUARDANDO','APROVADO','RECUSADO','ESTORNADO')
                                   NOT NULL DEFAULT 'AGUARDANDO',
    valor            DECIMAL(10,2) NOT NULL,
    data_pagamento   DATETIME      NULL,
    PRIMARY KEY (id_pagamento),
    CONSTRAINT fk_pagamento_pedido
        FOREIGN KEY (id_pedido) REFERENCES pedido (id_pedido)
        ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB COMMENT='Informações de pagamento dos pedidos';

-- =============================================================
-- DADOS DE EXEMPLO
-- =============================================================

-- ── clientes ─────────────────────────────────────────────────
INSERT INTO cliente (nome, email, telefone, cpf) VALUES
('Ana Paula Souza',       'ana.souza@email.com',      '(47) 99801-1234', '111.222.333-44'),
('Bruno Oliveira',        'bruno.oli@email.com',      '(48) 99701-5678', '222.333.444-55'),
('Carla Menezes',         'carla.m@email.com',        '(47) 98821-9012', '333.444.555-66'),
('Diego Rodrigues',       'diego.rod@email.com',      '(47) 99631-3456', '444.555.666-77'),
('Eduarda Ferreira',      'edu.ferreira@email.com',   '(48) 99541-7890', '555.666.777-88');

-- ── endereços ────────────────────────────────────────────────
INSERT INTO endereco (id_cliente, logradouro, numero, complemento, bairro, cidade, cep, principal) VALUES
(1, 'Rua das Palmeiras',      '123', 'Apto 2',  'Centro',          'Itajaí',           '88301-010', 1),
(2, 'Av. Atlântica',          '456', NULL,      'Meia Praia',      'Itapema',           '88220-000', 1),
(3, 'Rua XV de Novembro',     '789', 'Sala 3',  'Centro',          'Blumenau',          '89010-002', 1),
(4, 'Rua José Bonifácio',     '321', NULL,      'Velha Central',   'Blumenau',          '89036-001', 1),
(5, 'Rua Coronel Marcos Konder','654', 'Casa',  'Centro',          'Itajaí',           '88301-250', 1);

-- ── restaurantes ─────────────────────────────────────────────
INSERT INTO restaurante (nome, cnpj, telefone, email, categoria, taxa_entrega, tempo_entrega_min, nota_media) VALUES
('Pizza do Zé',          '11.222.333/0001-44', '(47) 3345-1111', 'contato@pizzadoze.com.br',       'Pizzaria',    5.99,  40, 4.70),
('Sushi Floripa',        '22.333.444/0001-55', '(48) 3212-2222', 'sushi@floripasushi.com.br',      'Japonesa',    7.99,  50, 4.80),
('Burguer Bros',         '33.444.555/0001-66', '(47) 3456-3333', 'atendimento@burguerbros.com.br', 'Lanches',     4.99,  30, 4.50),
('Cantina Bella Itália', '44.555.666/0001-77', '(47) 3567-4444', 'bella@cantinaitalia.com.br',     'Italiana',    6.50,  45, 4.60),
('Taco & Cia',           '55.666.777/0001-88', '(48) 3678-5555', 'oi@tacoecomp.com.br',            'Mexicana',    5.00,  35, 4.30);

-- ── produtos ─────────────────────────────────────────────────
INSERT INTO produto (id_restaurante, nome, descricao, preco, categoria) VALUES
-- Pizza do Zé
(1, 'Pizza Margherita',      'Molho de tomate, mussarela e manjericão fresco', 45.90, 'Prato Principal'),
(1, 'Pizza Calabresa',       'Calabresa fatiada, cebola e azeitona',           42.90, 'Prato Principal'),
(1, 'Refrigerante 2L',       'Coca-Cola, Guaraná ou Sprite',                    9.90, 'Bebida'),
-- Sushi Floripa
(2, 'Combinado 20 peças',    'Mix de niguiri, uramaki e temaki',               58.00, 'Prato Principal'),
(2, 'Temaki Salmão',         'Salmão fresco com cream cheese',                 22.90, 'Entrada'),
(2, 'Saquê 300ml',           'Saquê quente tradicional',                       18.00, 'Bebida'),
-- Burguer Bros
(3, 'Classic Smash Burger',  'Blend 180g, queijo cheddar, alface e tomate',   32.90, 'Lanche'),
(3, 'BBQ Bacon Burger',      'Blend 180g, bacon crocante e molho BBQ',         36.90, 'Lanche'),
(3, 'Batata Frita Grande',   'Batata rústica temperada',                       16.90, 'Acompanhamento'),
-- Cantina Bella Itália
(4, 'Fettuccine Alfredo',    'Massa fresca ao molho de manteiga e parmesão',  39.90, 'Prato Principal'),
(4, 'Lasanha à Bolonhesa',   'Camadas de massa, carne moída e molho bechamel',44.90, 'Prato Principal'),
(4, 'Tiramisù',              'Sobremesa italiana com mascarpone e café',       19.90, 'Sobremesa'),
-- Taco & Cia
(5, 'Combo 3 Tacos',         'Frango desfiado, guacamole e pico de gallo',    34.90, 'Prato Principal'),
(5, 'Burrito Carne',         'Carne bovina, arroz, feijão e cheddar',          31.90, 'Prato Principal'),
(5, 'Nachos com Molho',      'Tortilla chips com molho cheddar quente',        18.90, 'Entrada');

-- ── entregadores ─────────────────────────────────────────────
INSERT INTO entregador (nome, cpf, telefone, veiculo, placa) VALUES
('Fernando Lima',     '666.777.888-99', '(47) 99111-2233', 'Moto',       'ABC-1234'),
('Gabriela Santos',   '777.888.999-00', '(47) 98222-3344', 'Bicicleta',  NULL),
('Henrique Costa',    '888.999.000-11', '(48) 97333-4455', 'Moto',       'DEF-5678'),
('Isabela Nunes',     '999.000.111-22', '(47) 96444-5566', 'Carro',      'GHI-9012'),
('João Pedro Alves',  '000.111.222-33', '(48) 95555-6677', 'Moto',       'JKL-3456');

-- ── pedidos ──────────────────────────────────────────────────
INSERT INTO pedido (id_cliente, id_restaurante, id_endereco, id_entregador, status,
                    data_pedido, data_entrega, subtotal, taxa_entrega, total) VALUES
(1, 1, 1, 1, 'ENTREGUE',    '2025-06-01 19:30:00', '2025-06-01 20:15:00',  55.80, 5.99, 61.79),
(2, 2, 2, 3, 'ENTREGUE',    '2025-06-02 12:00:00', '2025-06-02 12:55:00',  80.90, 7.99, 88.89),
(3, 3, 3, 2, 'EM_ENTREGA',  '2025-06-03 18:45:00', NULL,                   49.80, 4.99, 54.79),
(4, 4, 4, 4, 'CONFIRMADO',  '2025-06-03 20:00:00', NULL,                   84.80, 6.50, 91.30),
(5, 5, 5, NULL,'PENDENTE',  '2025-06-03 20:30:00', NULL,                   34.90, 5.00, 39.90);

-- ── itens dos pedidos ────────────────────────────────────────
INSERT INTO item_pedido (id_pedido, id_produto, quantidade, preco_unitario, subtotal, observacao) VALUES
-- Pedido 1 — Pizza do Zé
(1, 1, 1, 45.90, 45.90, 'Sem azeitona'),
(1, 3, 1,  9.90,  9.90, NULL),
-- Pedido 2 — Sushi Floripa
(2, 4, 1, 58.00, 58.00, NULL),
(2, 6, 1, 18.00, 18.00, NULL),
(2, 5, 1, 22.90, 22.90, 'Sem cream cheese'),
-- Pedido 3 — Burguer Bros
(3, 7, 1, 32.90, 32.90, NULL),
(3, 9, 1, 16.90, 16.90, NULL),
-- Pedido 4 — Cantina Bella Itália
(4, 10, 1, 39.90, 39.90, NULL),
(4, 11, 1, 44.90, 44.90, NULL),
(4, 12, 1, 19.90, 19.90, 'Sem café'),
-- Pedido 5 — Taco & Cia
(5, 13, 1, 34.90, 34.90, NULL);

-- ── avaliações ───────────────────────────────────────────────
INSERT INTO avaliacao (id_pedido, id_cliente, id_restaurante, nota_comida, nota_entrega, comentario) VALUES
(1, 1, 1, 5, 5, 'Pizza chegou quentinha e o entregador foi super pontual!'),
(2, 2, 2, 5, 4, 'Sushi de excelente qualidade. Embalagem poderia ser melhor.');

-- ── pagamentos ───────────────────────────────────────────────
INSERT INTO pagamento (id_pedido, forma_pagamento, status_pagamento, valor, data_pagamento) VALUES
(1, 'PIX',            'APROVADO',   61.79, '2025-06-01 19:32:00'),
(2, 'CARTAO_CREDITO', 'APROVADO',   88.89, '2025-06-02 12:02:00'),
(3, 'CARTAO_DEBITO',  'APROVADO',   54.79, '2025-06-03 18:47:00'),
(4, 'PIX',            'AGUARDANDO', 91.30, NULL),
(5, 'DINHEIRO',       'AGUARDANDO', 39.90, NULL);

-- =============================================================
-- VERIFICAÇÃO RÁPIDA — consultas de conferência
-- =============================================================

-- Total de registros por tabela
SELECT 'cliente'     AS tabela, COUNT(*) AS registros FROM cliente
UNION ALL SELECT 'endereco',    COUNT(*) FROM endereco
UNION ALL SELECT 'restaurante', COUNT(*) FROM restaurante
UNION ALL SELECT 'produto',     COUNT(*) FROM produto
UNION ALL SELECT 'entregador',  COUNT(*) FROM entregador
UNION ALL SELECT 'pedido',      COUNT(*) FROM pedido
UNION ALL SELECT 'item_pedido', COUNT(*) FROM item_pedido
UNION ALL SELECT 'avaliacao',   COUNT(*) FROM avaliacao
UNION ALL SELECT 'pagamento',   COUNT(*) FROM pagamento;

-- Visão geral dos pedidos com cliente, restaurante e status
SELECT
    p.id_pedido,
    c.nome            AS cliente,
    r.nome            AS restaurante,
    p.status,
    p.total,
    pg.forma_pagamento,
    pg.status_pagamento
FROM pedido p
JOIN cliente     c  ON c.id_cliente     = p.id_cliente
JOIN restaurante r  ON r.id_restaurante = p.id_restaurante
JOIN pagamento   pg ON pg.id_pedido     = p.id_pedido
ORDER BY p.id_pedido;
