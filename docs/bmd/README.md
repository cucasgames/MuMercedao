# Auditoria dos BMDs do Cliente Test Season 22

Fonte em `IGCN/IGC.Server Suite-FULL-22.1.1.0 T2/Client/Cliente Test Season 22/Data`. As tabelas de referência ficam em `Local`. A pasta `Locale` não existe nesta instalação. As regras vêm de `Server/Files/Data`.

- [Pastas](pastas.csv) agrupa por diretório imediato. O ponto representa a raiz Data.
- [Arquivos](arquivos.csv) registra caminho, tamanho, formato, SHA-256, contagens estruturais, identificação do esqueleto e nomes de texturas. O total de cópias inclui o próprio arquivo. Campos vazios não se aplicam. A coluna sobra mede bytes depois do último bloco lido.
- [Itens](itens.csv) compara o catálogo ItemList.xml com os caminhos presentes na base, sem aplicar patches. Os CSVs usam UTF-8 e separador ponto e vírgula.

## Resultado de 18/12/2026

13.081 BMDs em 130 diretórios, 715.621.310 bytes. Foram lidos 12.971 modelos com malha, 32 esqueletos sem malha, 7 câmeras e duas tabelas auxiliares. Outros 62 arquivos foram conferidos com o manifesto LOCAL_S22.json. Os três de conexão foram excluídos da análise. Quatro BMDs 00 de Object3 têm cabeçalho vazio de 42 bytes. As 369 cópias idênticas além da primeira foram mantidas.

Player/player.bmd tem 60 ossos, 417 ações e 3.792 quadros somados. Ausência de malha é esperada em arquivos de animação. O identificador de esqueleto compara nomes, ordem e parentesco. A auditoria não testa a pose, a renderização ou a presença das texturas.

Das 4.897 referências de itens, 4.868 resolvem diretamente e sete resolvem removendo espaços ou pontos finais. Esses sete capacetes devem usar a grafia real na conversão web. Seis entradas usam Empty. Faltam no cliente base os seis modelos 16:284–289 e as dez joias 19:210–219. Não substituir por aproximação.

## Repetir a varredura

Na raiz de mu-web, execute `python tools/audit_data.py --node node` com Node instalado. Sem o argumento, o leitor usa apenas Python e pode demorar. O leitor de Local depende de docs/LOCAL_S22.json gerado por tools/local_bmd.py. O relatório não publica dados nem modifica o cliente original.
