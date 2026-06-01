-- SELECT * FROM cadastro_produtos;
-- SELECT Produto, `Preço Unitario` FROM cadastro_produtos; -- mostrar duas colunas, `bla bla` usa em palavras com espaço
/*
SELECT * FROM cadastro_produtos
WHERE `Preço Unitario` < 20;

SELECT * FROM cadastro_produtos
WHERE marca = 'logitech'; -- não é nome de coluna usa ''

SELECT * FROM cadastro_produtos
WHERE marca = 'hashtag'
AND `Preço Unitario` > 25;

SELECT * FROM cadastro_produtos
WHERE `Tipo do Produto` = 'mouse'
AND (marca = 'logitech' OR marca = 'multilaser'); -- colocar a marca é obrigatório porque tem que botar pelo menos uma 
ORDER BY `Preço Unitario` ASC; -- ASC = Crescente; Decrescente = DESC
*/

/*
-- Atividade 01

-- Mostrar todos os dados da tabela
SELECT * FROM materiais_construcao;

-- Mostrar apenas produtos e preços
SELECT produto, preco FROM materiais_construcao;
*/
/*
-- Atividade 02

-- Mostrar apenas produtos da categoria "cimento"
SELECT * FROM materiais_construcao
WHERE categoria = 'cimento';

-- Mostrar produtos com preço maior que 200
SELECT * FROM materiais_construcao
WHERE preco > 200;
*/
/*
-- Atividade 03

-- Produtos da categoria "agregado" com preço acima de 200
SELECT * FROM materiais_construcao
WHERE categoria = 'agregado'
AND `Preco` > 200;

-- Produtos da cat cimento com vendas maiores que 300 unidades
SELECT * FROM materiais_construcao
WHERE quantidade_vendida > 300;

-- Produtos do fornecedor "local" OU "votoran"
SELECT * FROM materiais_construcao
WHERE fornecedor = 'local' OR fornecedor = 'votoran';
*/