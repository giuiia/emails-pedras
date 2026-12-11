# E-mails Carnaval 2027 · Bloquinho do Sossego · Pousada das Pedras
# Mesmo template dos e-mails Verao 26/27 e Black Friday 2026 (faixa bege, logo sobre preto, banner, texto centralizado).
# Gera: images/ (banners, fotos, icones) e emails/ (3 HTMLs). Preview local: python3 gerar_emails_carnaval.py --preview
import os, sys
from PIL import Image
from playwright.sync_api import sync_playwright

D = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(D)                     # pasta /home/claude/carn
SRC = BASE + '/src/'                          # selo.png, kv.png, mv.png, op9.jpg, cafe.jpg
BANCO = '/mnt/user-data/uploads/pousada-das-pedras/04-Banco-de-Imagens/'
FONT = BASE + '/fonts/M.ttf'
IMGD = D + '/images/'; OUTD = D + '/emails/'
os.makedirs(IMGD, exist_ok=True); os.makedirs(OUTD, exist_ok=True)
PREVIEW = '--preview' in sys.argv
IMG = ('file://' + IMGD) if PREVIEW else 'https://raw.githubusercontent.com/giuiia/emails-pedras/main/Carnaval-2027/images/'
LOGO = 'https://raw.githubusercontent.com/giuiia/Pedras-EB/main/pedraslogo.png'
MOTOR = ('https://hbook.hsystem.com.br/Booking?companyId=62daa59f82345cb205532f55&amp;checkin=04/02/2027&amp;checkout=08/02/2027&amp;adults=2'
         '&amp;utm_source=rdstation&amp;utm_medium=email&amp;utm_campaign=carnaval27&amp;utm_content=')
TEAL = '#455d5c'; BEGE = '#ecc8a5'; ESC = '#0b0e0e'

def ent(s):
    return ''.join(c if ord(c) < 128 else '&#%d;' % ord(c) for c in s)

# ------------------------------------------------------------------ imagens
def foto_quadrada(src, nome, lado=330, foco=(.5, .5)):
    im = Image.open(src).convert('RGB'); w, h = im.size; m = min(w, h)
    x = int((w - m) * foco[0]); y = int((h - m) * foco[1])
    im.crop((x, y, x + m, y + m)).resize((lado, lado), Image.LANCZOS).save(IMGD + nome, quality=84)

ICONES = {  # viewBox 96, traco 5, mesma cor e peso dos icones do banco (icons/icon-*.png)
 'mala': '<rect x="20" y="36" width="56" height="38" rx="7"/><path d="M38 36v-8a5 5 0 0 1 5-5h10a5 5 0 0 1 5 5v8"/><path d="M36 36v38M60 36v38"/>',
 'sol': '<circle cx="48" cy="48" r="13"/><path d="M48 18v8M48 70v8M18 48h8M70 48h8M27 27l6 6M63 63l6 6M27 69l6-6M63 33l6-6"/>',
 'pijama': '<path d="M35 22 22 31l6 12 7-3v36h26V40l7 3 6-12-13-9c-3 5-7 7-13 7s-10-2-13-7z"/><path d="M48 29v47"/><circle cx="54" cy="46" r="1.2"/><circle cx="54" cy="58" r="1.2"/>',
 'casaco': '<path d="M37 21 25 27l-5 43h11l2-24v30h30V46l2 24h11l-5-43-12-6-11 16z"/><path d="M48 37v39M37 21l-3 14 14 2M59 21l3 14-14 2"/>',
 'livro': '<path d="M48 30c-8-6-18-8-28-7v46c10-1 20 1 28 7 8-6 18-8 28-7V23c-10-1-20 1-28 7z"/><path d="M48 30v46"/>',
 'coracao': '<path d="M48 74C24 59 18 44 24 34c6-9 18-9 24 2 6-11 18-11 24-2 6 10 0 25-24 40z"/>',
}

def render_png(pg, html, w, h, out, transparente=False):
    pg.set_viewport_size({'width': w, 'height': h})
    tmp = D + '/_tmp_render.html'; open(tmp, 'w').write(html)
    pg.goto('file://' + tmp); pg.wait_for_timeout(400); pg.evaluate('document.fonts.ready')
    pg.screenshot(path=out, omit_background=transparente)

def icone_html(nome):
    return ('<html><body style="margin:0;background:transparent"><svg width="96" height="96" viewBox="0 0 96 96" fill="none" stroke="%s" '
            'stroke-width="5" stroke-linecap="round" stroke-linejoin="round">%s</svg></body></html>' % (TEAL, ICONES[nome]))

CSSB = ('@font-face{font-family:M;src:url(file://%s) format("truetype");font-weight:100 900}*{margin:0;padding:0;box-sizing:border-box}'
        'body{width:1200px;height:560px;overflow:hidden;position:relative;font-family:M;color:#fff;text-align:center}'
        '.f{position:absolute;inset:0;background-size:cover}.g{position:absolute;inset:0}img{display:block;margin:0 auto}'
        '.fr{font-weight:500;font-size:30px;letter-spacing:.01em;text-shadow:0 2px 14px rgba(0,0,0,.4)}'
        '.fr b{font-weight:600;color:%s}.k{font-weight:500;font-size:17px;letter-spacing:.32em;margin-right:-.32em;text-transform:uppercase}') % (FONT, BEGE)

def banner_html(foto, pos, miolo, grad='radial-gradient(ellipse 60% 75% at 50% 45%,rgba(11,14,14,.55),rgba(11,14,14,.15) 80%)'):
    return ('<html><head><style>%s</style></head><body><div class="f" style="background-image:url(file://%s);background-position:%s"></div>'
            '<div class="g" style="background:%s"></div>%s</body></html>') % (CSSB, foto, pos, grad, miolo)

def marca(top=70, selo=96, kv=430):
    return ('<div style="position:absolute;left:0;right:0;top:%dpx"><img src="file://%sselo.png" style="width:%dpx">'
            '<img src="file://%skv.png" style="width:%dpx;margin-top:16px"></div>') % (top, SRC, selo, SRC, kv)

def gerar_imagens():
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        for n in ICONES:
            render_png(pg, icone_html(n), 96, 96, IMGD + 'icon-%s.png' % n, True)
        for n in ['mala', 'cafe', 'sol', 'hidro']:
            h = icone_html(n) if n in ICONES else None
            if h: render_png(pg, h.replace(TEAL, BEGE), 96, 96, IMGD + 'icon-%s-bege.png' % n, True)
        for n in ['cafe', 'hidro', 'montanha', 'piscina']:
            Image.open(BANCO + 'Otimizadas-para-LPs/icons/icon-%s.png' % n).save(IMGD + 'icon-%s.png' % n)
        # E01 · chale + serra
        render_png(pg, banner_html(BANCO + 'Fotos-novas-nov-2026/DSC00606.JPG', 'center 62%',
                   marca(70) + '<div class="fr" style="position:absolute;left:0;right:0;top:400px">Seu Carnaval pede <b>descanso.</b></div>'),
                   1200, 560, IMGD + 'banner-e01.png')
        # E02 · casal no por do sol (foto da opcao 9)
        render_png(pg, banner_html(SRC + 'op9.jpg', 'center 64%',
                   marca(60, 90, 400) + '<div class="fr" style="position:absolute;left:0;right:0;top:372px;font-size:29px">Saiu a programa&#231;&#227;o do<br><b>Bloquinho do Sossego</b></div>',
                   'radial-gradient(ellipse 60% 80% at 50% 45%,rgba(11,14,14,.5),rgba(11,14,14,.12) 80%)'),
                   1200, 560, IMGD + 'banner-e02.png')
        # E03 · contagem regressiva sobre a serra
        render_png(pg, banner_html(BANCO + 'Fotos-novas-nov-2026/DJI_0048.jpg', 'center 40%',
                   '<div style="position:absolute;left:0;right:0;top:46px"><img src="file://%sselo.png" style="width:92px"></div>' % SRC +
                   '<div style="position:absolute;left:0;right:0;top:150px"><div class="k">Faltam</div>'
                   '<div style="font-weight:700;font-size:150px;line-height:1;color:%s;margin-top:8px;text-shadow:0 3px 20px rgba(0,0,0,.3)">11<span style="font-size:.42em;font-weight:600;margin-left:18px">dias</span></div>' % BEGE +
                   '<div class="fr" style="margin-top:22px">Seu Carnaval ainda est&#225; <b>sem bloco?</b></div></div>',
                   'radial-gradient(ellipse 55% 80% at 50% 50%,rgba(11,14,14,.6),rgba(11,14,14,.2) 85%)'),
                   1200, 560, IMGD + 'banner-e03.png')
        b.close()
    for n in ['cafe', 'hidro']:  # bege a partir dos icones do banco
        im = Image.open(IMGD + 'icon-%s.png' % n).convert('RGBA'); a = im.getchannel('A')
        bg = Image.new('RGBA', im.size, (236, 200, 165, 255)); bg.putalpha(a); bg.save(IMGD + 'icon-%s-bege.png' % n)
    for f in ['banner-e01', 'banner-e02', 'banner-e03']:
        Image.open(IMGD + f + '.png').convert('RGB').save(IMGD + f + '.jpg', quality=82); os.remove(IMGD + f + '.png')
    # fotos do corpo
    foto_quadrada(BANCO + 'Otimizadas-para-LPs/piscina.JPG', 'foto-piscina.jpg', foco=(.45, .5))
    foto_quadrada(BANCO + 'Fotos-novas-nov-2026/DSC02358.jpg', 'foto-hidro.jpg', foco=(.5, .25))
    foto_quadrada(SRC + 'cafe.jpg', 'foto-cafe.jpg', foco=(.55, .5))
    foto_quadrada(BANCO + 'Fotos-novas-nov-2026/DSC00606.JPG', 'dia1-chegada.jpg', 240, (.6, .5))
    foto_quadrada(BANCO + 'Fotos-novas-nov-2026/DSC00490.jpg', 'dia2-cafe.jpg', 240, (.5, .5))
    foto_quadrada(BANCO + 'Otimizadas-para-LPs/piscina.JPG', 'dia3-piscina.jpg', 240, (.45, .5))
    foto_quadrada(BANCO + 'Fotos-novas-nov-2026/DSC02358.jpg', 'dia4-hidro.jpg', 240, (.5, .25))

# ------------------------------------------------------------------ blocos do e-mail
P = '<p style="margin:0 0 18px;font-size:16px;line-height:1.65;text-align:center;">%s</p>'
def ps(*t): return ''.join(P % x for x in t)
H = '<span style="color:#b98a5c;">%s</span>'

def bloco(inner, pad='38px 44px 0px 44px'):
    return ('<tr><td class="px" align="center" style="padding:%s;font-family:\'Montserrat\',Arial,sans-serif;color:#3c4443;text-align:center;">%s</td></tr>' % (pad, inner))

def eyebrow(t):
    return '<p style="margin:0 0 12px;font-family:\'Montserrat\',Arial,sans-serif;font-size:12px;font-weight:700;letter-spacing:3.5px;text-transform:uppercase;color:#b98a5c;">%s</p>' % t

def titulo(t):
    return '<p class="tt" style="margin:0 0 20px;font-family:\'Playfair Display\',Georgia,serif;font-size:28px;font-weight:bold;color:#0b0e0e;line-height:1.25;text-align:center;">%s</p>' % t

def botao(txt, utm, pad='26px 44px 6px 44px'):
    return ('<tr><td align="center" style="padding:%s;"><table role="presentation" cellpadding="0" cellspacing="0"><tr>'
            '<td align="center" bgcolor="#0b0e0e" style="border-radius:6px;">'
            '<a href="%s%s" target="_blank" style="display:inline-block;font-family:\'Montserrat\',Arial,sans-serif;font-size:15px;font-weight:bold;letter-spacing:.6px;text-transform:uppercase;color:#ecc8a5;text-decoration:none;padding:17px 38px;border-radius:6px;">%s</a>'
            '</td></tr></table></td></tr>') % (pad, MOTOR, utm, txt)

def icones3(itens, pad='30px 36px 4px 36px'):
    tds = ''.join('<td class="col3" width="33%%" align="center" valign="top" style="padding:0 6px;font-family:\'Montserrat\',Arial,sans-serif;">'
                  '<img src="%sicon-%s.png" width="44" height="44" alt="" style="display:block;width:44px;height:44px;margin:0 auto 10px;">'
                  '<p style="margin:0;font-size:12px;font-weight:700;letter-spacing:1.8px;text-transform:uppercase;color:#0b0e0e;line-height:1.4;">%s</p>'
                  '<p style="margin:4px 0 0;font-size:13px;color:#6b7674;line-height:1.45;">%s</p></td>' % (IMG, i, t, s) for i, t, s in itens)
    return '<tr><td class="px" style="padding:%s;"><table role="presentation" width="100%%" cellpadding="0" cellspacing="0"><tr>%s</tr></table></td></tr>' % (pad, tds)

def fotos3(itens):
    tds = ''.join('<td class="col3" width="33%%" style="padding:0 4px;"><img src="%s%s" width="165" alt="%s" style="display:block;width:100%%;height:auto;border-radius:10px;"></td>' % (IMG, f, a) for f, a in itens)
    return '<tr><td class="px" style="padding:26px 40px 0 40px;"><table role="presentation" width="100%%" cellpadding="0" cellspacing="0"><tr>%s</tr></table></td></tr>' % tds

def destaque_escuro(linhas):
    return ('<tr><td class="px" style="padding:14px 44px 0 44px;"><table role="presentation" width="100%%" cellpadding="0" cellspacing="0"><tr>'
            '<td align="center" bgcolor="#0b0e0e" style="border-radius:16px;padding:28px 24px;font-family:\'Montserrat\',Arial,sans-serif;">%s</td></tr></table></td></tr>') % linhas

def lineup(dias):
    # programacao em formato de cartaz de bloco: um bloco por dia, foto pequena + icone + texto
    rows = ''
    for i, (foto, icon, dia, nome, txt) in enumerate(dias):
        borda = '' if i == len(dias) - 1 else 'border-bottom:1px solid #2a3231;'
        rows += ('<tr><td style="padding:18px 0;%s"><table role="presentation" width="100%%" cellpadding="0" cellspacing="0"><tr>'
                 '<td width="104" valign="top" style="padding-right:16px;"><img class="dia" src="%s%s" width="104" height="104" alt="%s" style="display:block;width:104px;height:104px;border-radius:10px;"></td>'
                 '<td valign="top" style="font-family:\'Montserrat\',Arial,sans-serif;text-align:left;">'
                 '<table role="presentation" cellpadding="0" cellspacing="0" style="margin:0 0 4px;"><tr><td style="padding-right:8px;"><img src="%sicon-%s-bege.png" width="22" height="22" alt="" style="display:block;width:22px;height:22px;"></td>'
                 '<td style="font-family:\'Montserrat\',Arial,sans-serif;font-size:11px;font-weight:700;letter-spacing:2.5px;text-transform:uppercase;color:#ecc8a5;">%s</td></tr></table>'
                 '<p style="margin:0 0 6px;font-family:\'Playfair Display\',Georgia,serif;font-size:20px;font-weight:bold;color:#ffffff;line-height:1.25;">%s</p>'
                 '<p style="margin:0;font-size:14px;line-height:1.55;color:#c9cfce;">%s</p></td></tr></table></td></tr>') % (borda, IMG, foto, nome, IMG, icon, dia, nome, txt)
    return ('<tr><td class="px" style="padding:10px 32px 0 32px;"><table role="presentation" width="100%%" cellpadding="0" cellspacing="0"><tr>'
            '<td bgcolor="#0b0e0e" style="border-radius:16px;padding:22px 24px 8px 24px;">'
            '<p style="margin:0 0 4px;text-align:center;font-family:\'Montserrat\',Arial,sans-serif;font-size:11px;font-weight:700;letter-spacing:3.5px;text-transform:uppercase;color:#ecc8a5;">Programa&#231;&#227;o oficial</p>'
            '<p style="margin:0 0 6px;text-align:center;font-family:\'Playfair Display\',Georgia,serif;font-size:22px;font-weight:bold;color:#ffffff;">Bloquinho do Sossego</p>'
            '<table role="presentation" width="100%%" cellpadding="0" cellspacing="0">%s</table></td></tr></table></td></tr>') % rows

def prova_social():
    return ('<tr><td class="px" style="padding:22px 44px 0 44px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>'
            '<td align="center" style="border-top:1px solid #e2ddd5;border-bottom:1px solid #e2ddd5;padding:16px 10px;font-family:\'Montserrat\',Arial,sans-serif;">'
            '<p style="margin:0 0 6px;font-size:18px;letter-spacing:4px;color:#c99a68;">&#9733;&#9733;&#9733;&#9733;&#9733;</p>'
            '<p style="margin:0;font-size:12px;font-weight:700;letter-spacing:1.6px;text-transform:uppercase;color:#0b0e0e;line-height:1.7;">'
            'Acesso 100% asfaltado &middot; Nota 4,7 no Google &middot; 9,3 no Booking</p></td></tr></table></td></tr>')

def checklist(itens):
    lis = ''.join('<tr><td width="52" valign="middle" style="padding:9px 14px 9px 0;"><img src="%sicon-%s.png" width="38" height="38" alt="" style="display:block;width:38px;height:38px;"></td>'
                  '<td valign="middle" style="padding:9px 0;font-family:\'Montserrat\',Arial,sans-serif;font-size:16px;color:#0b0e0e;text-align:left;line-height:1.4;">'
                  '<span style="color:#b98a5c;font-weight:700;">&#10003;</span>&nbsp; %s</td></tr>' % (IMG, i, t) for i, t in itens)
    return ('<tr><td class="px" style="padding:8px 44px 0 44px;"><table role="presentation" width="100%%" cellpadding="0" cellspacing="0"><tr>'
            '<td style="border:2px dashed #c99a68;border-radius:16px;padding:22px 26px 14px 26px;background:#fbf7f1;">'
            '<p style="margin:0 0 8px;text-align:center;font-family:\'Montserrat\',Arial,sans-serif;font-size:11px;font-weight:700;letter-spacing:3px;text-transform:uppercase;color:#b98a5c;">Etiqueta da mala</p>'
            '<p style="margin:0 0 10px;text-align:center;font-family:\'Playfair Display\',Georgia,serif;font-size:21px;font-weight:bold;color:#0b0e0e;">Checklist do Bloquinho do Sossego</p>'
            '<table role="presentation" align="center" cellpadding="0" cellspacing="0">%s</table></td></tr></table></td></tr>') % lis

LEGAL = 'Hospedagem para o feriado de Carnaval 2027, sujeita &#224; disponibilidade. Reservas pelo site oficial da Pousada das Pedras.'

def email(meta, banner, alt, corpo):
    head = '''<!--
============================================================
 CARNAVAL 2027 - BLOQUINHO DO SOSSEGO - %(codigo)s
 Disparo: %(quando)s
 Publico: Base geral + base engajada (sem segmentacao)
 ------------------------------------------------------------
 ASSUNTO:        %(assunto)s
 ASSUNTO (A/B):  %(ab)s
 PREVIEW TEXT:   %(preview)s
 ------------------------------------------------------------
 Assunto e preview NAO fazem parte do HTML: cole nos campos
 proprios do RD Station. O preview ja esta embutido como
 preheader oculto no inicio do corpo.

 IMAGENS: github.com/giuiia/emails-pedras > Carnaval-2027/images/
============================================================
-->
''' % meta
    return head + ('''<!DOCTYPE html>
<html lang="pt-BR" xmlns="http://www.w3.org/1999/xhtml">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta http-equiv="X-UA-Compatible" content="IE=edge">
<title>%s</title>
<!--[if mso]><style>* {font-family: Arial, sans-serif !important;}</style><![endif]-->
<style>
  @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;0,700;1,500&family=Montserrat:wght@400;500;600;700&display=swap');
  body{margin:0;padding:0;background:#e9e6e1;}
  table{border-collapse:collapse;}
  img{border:0;display:block;line-height:100%%;outline:none;text-decoration:none;-ms-interpolation-mode:bicubic;}
  a{color:#0b0e0e;}
  @media only screen and (max-width:620px){
    .wrap{width:100%% !important;}
    .px{padding-left:22px !important;padding-right:22px !important;}
    .tt{font-size:25px !important;}
    .dia{width:76px !important;height:76px !important;}
  }
</style>
</head>
<body>
<div style="display:none;max-height:0;overflow:hidden;opacity:0;mso-hide:all;font-size:1px;line-height:1px;color:#e9e6e1;">
  %s&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;
</div>

<table role="presentation" width="100%%" cellpadding="0" cellspacing="0" style="background:#e9e6e1;">
  <tr>
    <td align="center" style="padding:24px 12px;">
      <table role="presentation" class="wrap" width="600" cellpadding="0" cellspacing="0" style="width:600px;max-width:600px;background:#ffffff;border-radius:14px;overflow:hidden;">

        <!-- FAIXA SUPERIOR: selo Carnaval 2027 (sem datas) -->
        <tr>
          <td align="center" style="background:#ecc8a5;padding:12px 24px;font-family:'Montserrat',Arial,sans-serif;font-size:12px;font-weight:700;letter-spacing:2.5px;text-transform:uppercase;color:#0b0e0e;">
            Carnaval 2027 &middot; Bloquinho do Sossego
          </td>
        </tr>

        <!-- CABECALHO: logo sobre preto -->
        <tr>
          <td align="center" style="background:#0b0e0e;padding:24px 24px;">
            <img src="%s" width="170" alt="Pousada das Pedras, Monte Verde, MG" style="width:170px;height:auto;margin:0 auto;">
          </td>
        </tr>

        <!-- BANNER -->
        <tr>
          <td style="padding:0;">
            <a href="%s%s" target="_blank"><img src="%s%s" width="600" alt="%s" style="display:block;width:100%%;height:auto;"></a>
          </td>
        </tr>

%s

        <!-- TEXTO LEGAL -->
        <tr>
          <td class="px" align="center" style="padding:24px 44px 34px 44px;font-family:'Montserrat',Arial,sans-serif;">
            <p style="margin:0;font-size:11px;line-height:1.6;color:#8a9492;text-align:center;">%s</p>
          </td>
        </tr>

        <!-- RODAPE -->
        <tr>
          <td align="center" style="background:#0b0e0e;padding:30px 24px;font-family:'Montserrat',Arial,sans-serif;">
            <img src="%s" width="140" alt="Pousada das Pedras" style="width:140px;height:auto;margin:0 auto 14px;">
            <p style="margin:0 0 10px;font-size:13px;color:#ecc8a5;"><a href="https://instagram.com/pousadadaspedrasmv" target="_blank" style="color:#ecc8a5;text-decoration:none;">@pousadadaspedrasmv</a></p>
            <p style="margin:0 0 10px;font-size:11.5px;color:#9aa5a3;line-height:1.6;">Rod. Dep. Agostinho Patrus, km 3, Distrito de Monte Verde, Camanducaia - MG</p>
            <p style="margin:0;font-size:11px;color:#9aa5a3;line-height:1.6;">&copy; 2026 Pousada das Pedras. Todos os direitos reservados.</p>
          </td>
        </tr>

      </table>
    </td>
  </tr>
</table>
</body>
</html>
''') % (ent(meta['assunto']), ent(meta['preview']), LOGO, MOTOR, meta['utm'], IMG, banner, ent(alt), corpo, LEGAL, LOGO)

E = []

# ---------- E01 · Lancamento ----------
corpo = (bloco(eyebrow('Seu Carnaval pede sossego!') + titulo('Vem a&#237; o ' + H % 'Bloquinho do Sossego!') +
           ps('Enquanto muita gente se prepara para cair na folia, voc&#234; pode escolher um Carnaval diferente.',
              'Imagine trocar a multid&#227;o por momentos de tranquilidade, a correria por um caf&#233; da manh&#227; sem pressa e a agita&#231;&#227;o por dias de aconchego em Monte Verde.',
              'Na Pousada das Pedras, o seu &#250;nico compromisso &#233; aproveitar cada momento.')) +
         icones3([('cafe', 'Caf&#233; sem pressa', 'Mesa farta e mineira'), ('hidro', 'Relaxar a dois', 'Hidromassagem no chal&#233;'), ('montanha', 'Vista da serra', 'A Mantiqueira na janela')], '6px 36px 8px 36px') +
         destaque_escuro('<p style="margin:0 0 10px;font-size:12px;font-weight:700;letter-spacing:3.5px;text-transform:uppercase;color:#ecc8a5;">Reservas abertas</p>'
                         '<p style="margin:0 0 8px;font-family:\'Playfair Display\',Georgia,serif;font-size:24px;font-weight:bold;color:#ffffff;line-height:1.3;">Feriado de Carnaval 2027</p>'
                         '<p style="margin:0;font-size:15px;color:#c9cfce;line-height:1.5;">Seu bloco &#233; o do descanso! Garanta sua hospedagem e venha aproveitar.</p>') +
         botao('Quero entrar no Bloquinho', 'email01') +
         fotos3([('foto-piscina.jpg', 'Piscina de &#225;gua natural da Pousada das Pedras'), ('foto-hidro.jpg', 'Hidromassagem do chal&#233;'), ('foto-cafe.jpg', 'Caf&#233; da manh&#227; mineiro')]))
E.append(('email01-lancamento.html', email(dict(codigo='E01 - Lancamento', quando='qui, 10/12/2026 (sugerido no briefing)', utm='email01',
          assunto='Seu Carnaval tem um novo bloco: o do sossego!', ab='Abadá? Não. Pijama! 😴',
          preview='Esqueça a folia e aproveite o feriado para descansar em Monte Verde.'),
          'banner-e01.jpg', 'Chalé da Pousada das Pedras com vista para a serra', corpo)))

# ---------- E02 · Experiencia ----------
corpo = (bloco(titulo('Saiu a programa&#231;&#227;o oficial do ' + H % 'Bloquinho do Sossego!') +
           ps('Todo bloco que se preza tem programa&#231;&#227;o. O nosso tamb&#233;m, s&#243; que sem trio el&#233;trico, sem fila e sem hora marcada.')) +
         lineup([('dia1-chegada.jpg', 'mala', '1&#186; dia', 'Concentra&#231;&#227;o',
                  'Chegada em Monte Verde, check-in e o primeiro fim de tarde na serra. A folia fica para tr&#225;s junto com o tr&#226;nsito da cidade.'),
                 ('dia2-cafe.jpg', 'cafe', '2&#186; dia', 'Desfile do caf&#233; da manh&#227;',
                  'Mesa farta, caf&#233; sem pressa e nenhum compromisso depois. Se quiser, um passeio pelo centrinho de Monte Verde.'),
                 ('dia3-piscina.jpg', 'sol', '3&#186; dia', 'Bloco livre',
                  'Natureza, piscina de &#225;gua natural da pousada, um bom livro ou um cochilo &#224; tarde. Voc&#234; decide o ritmo.'),
                 ('dia4-hidro.jpg', 'hidro', '&#218;ltimo dia', 'Grande final',
                  'Hidromassagem a dois e um fim de tarde com vista para a Mantiqueira, para encerrar o feriado do jeito que ele deveria ser: descansando.')]) +
         bloco(ps('Enquanto muita gente volta do Carnaval precisando de f&#233;rias, <strong>voc&#234; volta renovado.</strong>'), '30px 44px 0 44px') +
         prova_social() + botao('Quero essa programa&#231;&#227;o', 'email02'))
E.append(('email02-experiencia.html', email(dict(codigo='E02 - Experiencia (programacao do bloco)', quando='qui, 07/01/2027', utm='email02',
          assunto='A programação do Bloquinho do Sossego saiu!', ab='Um feriado. Duas pessoas. Nenhuma pressa.',
          preview='Café sem pressa, hidromassagem e a serra só para vocês dois neste Carnaval.'),
          'banner-e02.jpg', 'Casal ao pôr do sol na Pousada das Pedras', corpo)))

# ---------- E03 · Ultima chamada ----------
corpo = (bloco(titulo('O Bloquinho do Sossego ' + H % 'sai em 11 dias!') +
           ps('O Carnaval est&#225; chegando e daqui a pouco come&#231;a a correria de sempre: estrada cheia, multid&#227;o, barulho e aquele cansa&#231;o que dura a semana inteira depois do feriado.',
              '<strong>Ainda d&#225; tempo de escolher outro bloco.</strong>')) +
         checklist([('pijama', 'Pijama confort&#225;vel'), ('casaco', 'Um casaquinho para o fim de tarde na serra'),
                    ('livro', 'Aquele livro parado na estante'), ('coracao', 'Quem voc&#234; ama')]) +
         bloco(ps('O resto (caf&#233; da manh&#227;, hidromassagem, vista da serra e tranquilidade) fica por nossa conta.') +
               '<p style="margin:0;font-size:12px;font-weight:700;letter-spacing:2.5px;text-transform:uppercase;color:#6b7674;">Feriado de Carnaval &middot; Pousada das Pedras, Monte Verde</p>', '28px 44px 0 44px') +
         botao('Garantir meu Carnaval', 'email03'))
E.append(('email03-ultima-chamada.html', email(dict(codigo='E03 - Ultima chamada', quando='ter, 26/01/2027', utm='email03',
          assunto='Seu Carnaval ainda está sem bloco?', ab='Faltam 11 dias. Já escolheu o seu bloco?',
          preview='O Bloquinho do Sossego sai neste feriado de Carnaval. Ainda dá tempo de garantir o seu lugar.'),
          'banner-e03.jpg', 'Vista da Serra da Mantiqueira em Monte Verde', corpo)))

if __name__ == '__main__':
    if '--sem-imagens' not in sys.argv:
        gerar_imagens()
    for nome, h in E:
        open(OUTD + nome, 'w', encoding='utf-8').write(h)
    print(len(E), 'e-mails', 'PREVIEW' if PREVIEW else '')
