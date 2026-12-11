# E-mails Carnaval 2027 · Bloquinho do Sossego · Pousada das Pedras

3 arquivos HTML no mesmo template dos e-mails do Verão 26/27 e da Black Friday. Sem desconto, sem cupom, sem mínimo de diárias e sem datas no corpo.
Todos os botões (e o banner) abrem o motor com check-in 04/02, check-out 08/02, 2 adultos e a UTM de cada disparo.

## Assunto, preview e envio

Assunto e preview não vão no HTML. Cole nos campos próprios do RD Station (o preview já está embutido como preheader oculto).
Público dos 3: base geral + base engajada, sem segmentação.

| Arquivo | Quando | Assunto (A) | Assunto (B, teste A/B) | Preview |
|---|---|---|---|---|
| `email01-lancamento.html` | qui, 10/12/2026 | Seu Carnaval tem um novo bloco: o do sossego! | Abadá? Não. Pijama! 😴 | Esqueça a folia e aproveite o feriado para descansar em Monte Verde. |
| `email02-experiencia.html` | qui, 07/01/2027 | A programação do Bloquinho do Sossego saiu! | Um feriado. Duas pessoas. Nenhuma pressa. | Café sem pressa, hidromassagem e a serra só para vocês dois neste Carnaval. |
| `email03-ultima-chamada.html` | ter, 26/01/2027 | Seu Carnaval ainda está sem bloco? | Faltam 11 dias. Já escolheu o seu bloco? | O Bloquinho do Sossego sai neste feriado de Carnaval. Ainda dá tempo de garantir o seu lugar. |

E-mail 03: se até 26/01 a ocupação real do feriado estiver alta (confirmada no motor), dá para trocar o assunto B por um de disponibilidade (ex.: "Últimos chalés para o Carnaval"). Sem essa confirmação, manter só a urgência da data.
Se o e-mail 03 sair em outra data, revisar o "11 dias" no banner, no título e no assunto B.

## Imagens no GitHub

Suba o conteúdo da pasta `images/` para `github.com/giuiia/emails-pedras`, dentro de `Carnaval-2027/images/`.
Copie só os arquivos, sem arrastar a pasta inteira, para não criar pasta dentro de pasta.

Endereço base das imagens:
`https://raw.githubusercontent.com/giuiia/emails-pedras/main/Carnaval-2027/images/`

Os HTMLs ficam em `Carnaval-2027/emails/` e entram no RD pelo link raw:
`https://raw.githubusercontent.com/giuiia/emails-pedras/main/Carnaval-2027/emails/<arquivo>.html`

## Links e rastreamento

Motor: `https://hbook.hsystem.com.br/Booking?companyId=62daa59f82345cb205532f55&checkin=04/02/2027&checkout=08/02/2027&adults=2&utm_source=rdstation&utm_medium=email&utm_campaign=carnaval27&utm_content=email0X`

## Antes de disparar

- Testar os links com UTM no motor (pendência da Paulinha no briefing).
- Conferir no RD se as imagens carregaram depois do upload no GitHub.

## Ajustes

O gerador fica em `_fonte/gerar_emails_carnaval.py` (banners, ícones, fotos e HTMLs).
Ícones novos (mala, sol, pijama, casaco, livro, coração) foram feitos no mesmo traço e cor dos ícones do banco (#455d5c); as versões `-bege` são as do cartaz escuro da programação.
