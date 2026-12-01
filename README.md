# Simulando um Malware de Captura de Dados Simples em Python (DIO)

Oi! Esse é o meu projeto do desafio da DIO sobre Ransomware e Keylogger
em Python. Optei por documentar em detalhes os conceitos, meus estudos
e reflexões, em vez de implementar os exemplos completos. A única parte
que implementei de fato foi a criptografia de arquivo em si, usada só
em uns arquivos de teste que eu mesmo criei.

## O que tem nesse repositório

```
.
├── README.md
├── scripts/
│   └── 01-cripto-exemplo.py   -> cripta/descripta arquivo de teste com Fernet
└── images/                    -> prints que fui tirando enquanto estudava
```

## Parte 1 - Entendendo o Ransomware

### Como funciona, no conceito

1. **Infecção** - o malware chega na máquina da vítima (phishing, anexo
   de e-mail, site comprometido, pendrive infectado, etc.)
2. **Geração/obtenção da chave** - o ransomware gera uma chave de
   criptografia (ou recebe ela de um servidor controlado pelo
   atacante)
3. **Varredura de arquivos** - ele procura arquivos interessantes na
   máquina (documentos, fotos, planilhas) - geralmente ignora arquivos
   de sistema pra não travar o Windows/Linux e impedir a vítima de nem
   conseguir pagar
4. **Criptografia** - cada arquivo encontrado é criptografado com a
   chave gerada. Normalmente também muda a extensão do arquivo (tipo
   `foto.jpg` vira `foto.jpg.locked`)
5. **Nota de resgate** - deixa um arquivo tipo `COMO_RECUPERAR_SEUS_ARQUIVOS.txt`
   explicando que os arquivos foram sequestrados e como "pagar" (quase
   sempre em criptomoeda, pra dificultar rastreio)
6. **Decisão da vítima** - pagar não é garantia nenhuma de receber a
   chave de volta, e pagar só incentiva mais ataques

### A parte que eu implementei (só a criptografia, em arquivo de teste)

O arquivo `scripts/01-cripto-exemplo.py` mostra só o passo 2 e 4 ali de
cima, isolado - gerar uma chave e usar ela pra criptografar/descriptografar
arquivo, usando a biblioteca `Fernet` (que é a que tava no material do
curso). Ele só trabalha em cima de uma pasta `arquivos_teste/` que o
próprio script cria, então não corre risco nenhum de bagunçar arquivo
de verdade.

Pra testar:

```bash
cd scripts
pip install cryptography

# 1. gera uma chave e salva localmente
python3 01-cripto-exemplo.py gerar-chave

# 2. cria uns arquivos de mentirinha pra testar
python3 01-cripto-exemplo.py criar-arquivos-teste

# 3. criptografa os arquivos de teste
python3 01-cripto-exemplo.py criptografar

# 4. descriptografa de volta
python3 01-cripto-exemplo.py descriptografar
```

Reparei testando que:
- Sem a chave certa, o `decrypt()` simplesmente dá erro - não tem
  "jeitinho" de abrir o arquivo de volta sem ela. Isso mostra bem por
  que pagar resgate (ou não) depende 100% de confiar que o atacante vai
  mandar a chave certa.
- Eu de propósito **não** implementei a parte de ficar procurando
  arquivo pela máquina toda, nem mudar extensão, nem gerar nota de
  resgate - isso já seria a parte "maliciosa de verdade" do negócio, e
  não precisava disso pra entender o conceito de criptografia.

## Parte 2 - Entendendo o Keylogger

Esse eu decidi não implementar nem a parte "isolada seguinte", porque
não tem uma parte isolada segura - capturar tecla digitada já é o
malware inteiro funcionando. Mas documentei como funciona na teoria:

### Como funciona, no conceito

1. **Hooking do teclado** - o programa registra uma função que fica
   "escutando" todo evento de tecla pressionada no sistema operacional
   (no material do curso, isso é feito com a lib `pynput`)
2. **Registro em arquivo** - cada tecla capturada vai sendo escrita num
   arquivo `.txt` (ou em memória), formando um histórico de tudo que a
   vítima digitou - senhas, mensagens, número de cartão, etc.
3. **Deixar furtivo** - pra não ser percebido, o malware de verdade
   costuma rodar em segundo plano, sem janela visível, às vezes se
   disfarçando de outro processo ou se instalando pra iniciar
   automaticamente com o sistema
4. **Exfiltração** - de tempos em tempos, o arquivo com tudo capturado
   é mandado pra fora (por e-mail, upload pra um servidor, etc.), sem a
   vítima saber

### Pseudocódigo comentado (não é código que roda, é só pra mostrar o fluxo)

```
importar biblioteca_de_captura_de_teclado

função ao_pressionar_tecla(tecla):
    escrever tecla no arquivo de log
    # aqui que o keylogger de verdade ficaria realmente ativo

a cada X minutos:
    ler arquivo de log acumulado
    enviar esse conteúdo por e-mail/servidor remoto
    limpar o log local

iniciar escuta de teclado em segundo plano, sem janela visível
```

Decidi não transformar isso em código Python de verdade porque, assim
que eu colocasse a parte de "escutar teclado real" rodando, já teria um
keylogger funcional de verdade no meu computador/repositório - não tem
"só uma partezinha segura" nesse caso como teve no ransomware (ali pelo
menos a criptografia sozinha, sem o resto, não faz mal nenhum).

## Parte 3 - Como se proteger (defesa e mitigação)

Essa foi a parte que eu achei mais importante do desafio, então tentei
caprichar:

**Contra Ransomware:**
- Backup regular e OFFLINE (se o backup tá conectado na mesma rede, o
  ransomware pode criptografar ele também)
- Antivírus/EDR atualizado, com proteção específica contra ransomware
  (muitos antivírus modernos monitoram comportamento tipo "um processo
  criptografando muitos arquivos rapidamente" e bloqueiam na hora)
- Cuidado com anexo de e-mail e link suspeito (phishing ainda é a porta
  de entrada mais comum)
- Manter sistema operacional e programas atualizados (muito ransomware
  explora vulnerabilidade conhecida que já tem correção disponível)
- Segmentação de rede, pra um ransomware não conseguir se espalhar
  fácil de uma máquina pra outra

**Contra Keylogger:**
- Antivírus com proteção anti-keylogger / anti-spyware
- Teclado virtual pra digitar senha em situação sensível (alguns
  keyloggers simples só capturam teclado físico)
- Autenticação em duas etapas (mesmo se a senha vazar, o atacante ainda
  precisa do segundo fator)
- Firewall monitorando conexões de saída estranhas (um keylogger
  mandando dados pra fora geralmente gera trafego de rede incomum)
- Sandboxing/máquina virtual pra abrir arquivo suspeito, sem expor o
  sistema principal

**No geral, pros dois:**
- Conscientização é a defesa mais importante de todas - a maioria das
  infecções começa com a própria pessoa clicando em algo que não
  devia. Nenhum antivírus substitui isso.
- Princípio do menor privilégio: usuário comum (sem privilégio de
  administrador) no dia a dia limita o estrago que um malware consegue
  fazer mesmo se conseguir rodar.

## O que eu aprendi fazendo esse desafio

- Criptografia simétrica (tipo o Fernet) é surpreendentemente simples
  de implementar - a parte "difícil" de um ransomware de verdade não é
  a criptografia em si, é toda a logística em volta (varredura de
  arquivo, evasão de antivírus, comunicação com servidor do atacante).
- Backup offline continua sendo, de longe, a defesa mais eficaz contra
  ransomware - mesmo que tudo mais falhe, se eu tenho backup
  desconectado, o estrago é bem menor.

## Referências que usei pra estudar

- [Python - Documentação Oficial](https://docs.python.org/3/)
- [Cryptography (Fernet)](https://cryptography.io/en/latest/fernet/)
- [pynput - Biblioteca de Captura de Teclado](https://pynput.readthedocs.io/)
- [smtplib - Envio de E-mails com Python](https://docs.python.org/3/library/smtplib.html)
