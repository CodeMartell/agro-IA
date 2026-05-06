---
marp: true
theme: kairos
paginate: true
html: true
---

<!--
  ╔══════════════════════════════════════════════════════════╗
  ║   KAIROS AIR — Apresentação de Slides                   ║
  ║   Baseada no template-apresentacao.pptx original        ║
  ║                                                          ║
  ║   Como editar este arquivo:                             ║
  ║   • Cada slide é separado por ---                       ║
  ║   • Altere textos diretamente no Markdown               ║
  ║   • Para mudar cores/fontes, edite kairos-theme.css     ║
  ║   • Para trocar imagens, substitua os arquivos em       ║
  ║     assets/ mantendo os mesmos nomes                    ║
  ╚══════════════════════════════════════════════════════════╝
-->

<!-- _class: cover -->
<!-- _paginate: false -->

<img class="logo" src="./assets/image2.png" alt="AX Academy logo">

<div class="cover-content">
  <h1>BOT Buscador e alerta<br>de passagens aéreas</h1>
  <div class="cover-meta">
    Aluno: Rômulo Lira<br>
    AX Academy · Digital Transformation · Abril/2026
  </div>
</div>

---

<!-- _class: sumario -->
<!-- _paginate: false -->

<div class="sumario-titulo">Sumário</div>

<div class="sumario-lista">
  <div class="sumario-item"><span class="sumario-num">1.</span> Problema</div>
  <div class="sumario-item"><span class="sumario-num">2.</span> Contexto</div>
  <div class="sumario-item"><span class="sumario-num">3.</span> Solução</div>
  <div class="sumario-item"><span class="sumario-num">4.</span> Tecnologias</div>
  <div class="sumario-item"><span class="sumario-num">5.</span> Demonstração</div>
</div>

---

<!-- _class: content -->

<!-- Ilustração SVG: pessoa frustrada com preços na tela -->
<svg class="illustration" width="210" height="190" viewBox="0 0 210 190" xmlns="http://www.w3.org/2000/svg">
  <!-- Monitor -->
  <rect x="30" y="20" width="150" height="100" rx="8" fill="#fdf1f4" stroke="#DB99AD" stroke-width="2.5"/>
  <rect x="40" y="30" width="130" height="80" rx="4" fill="#fff" stroke="#DB99AD" stroke-width="1.5"/>
  <!-- Preço 1 -->
  <text x="52" y="58" font-family="Trebuchet MS,sans-serif" font-size="13" fill="#1E0A0A" font-weight="bold">R$ 1.200</text>
  <line x1="52" y1="63" x2="130" y2="63" stroke="#A50033" stroke-width="1.2"/>
  <!-- Preço 2 - subindo -->
  <text x="52" y="82" font-family="Trebuchet MS,sans-serif" font-size="13" fill="#A50033" font-weight="bold">R$ 1.650 ↑</text>
  <line x1="52" y1="87" x2="130" y2="87" stroke="#DB99AD" stroke-width="1"/>
  <!-- Preço 3 -->
  <text x="52" y="104" font-family="Trebuchet MS,sans-serif" font-size="11" fill="#BF4C70">R$ 2.100 ↑↑</text>
  <!-- Pé do monitor -->
  <rect x="95" y="120" width="20" height="14" rx="2" fill="#DB99AD"/>
  <rect x="75" y="134" width="60" height="6" rx="3" fill="#DB99AD"/>
  <!-- Pessoa -->
  <circle cx="168" cy="148" r="14" fill="#fdf1f4" stroke="#BF4C70" stroke-width="2"/>
  <text x="162" y="153" font-family="sans-serif" font-size="14">😤</text>
  <!-- Balão de fala -->
  <path d="M148 130 Q138 118 148 112 Q165 106 170 118 Q176 130 160 132 Z" fill="#fdf1f4" stroke="#DB99AD" stroke-width="1.5"/>
  <text x="146" y="123" font-family="sans-serif" font-size="10">?!</text>
  <!-- Relogio -->
  <circle cx="50" cy="160" r="16" fill="none" stroke="#A50033" stroke-width="2"/>
  <line x1="50" y1="160" x2="50" y2="148" stroke="#A50033" stroke-width="2" stroke-linecap="round"/>
  <line x1="50" y1="160" x2="60" y2="162" stroke="#A50033" stroke-width="2" stroke-linecap="round"/>
  <text x="38" y="183" font-family="Trebuchet MS,sans-serif" font-size="9" fill="#BF4C70">tempo perdido</text>
</svg>

<div class="slide-header">
  <div class="section-label">Seção 01</div>
  <h1>Problema</h1>
</div>

<div class="slide-body">
  <p class="lead">Monitorar preços de passagens para o destino desejado pode ser algo cansativo e ineficiente.</p>
  <ul>
    <li><strong>Passagens aéreas variam de preço</strong> várias vezes ao dia.</li>
    <li><strong>O usuário precisa acessar sites</strong> manualmente e repetidamente para encontrar uma boa oferta.</li>
    <li><strong>É fácil perder uma promoção</strong> por não estar online no momento certo.</li>
    <li><strong>Comparar preços</strong> entre diferentes datas e companhias consome muito tempo.</li>
  </ul>
</div>

---

<!-- _class: content -->

<!-- Ilustração SVG: mapa do Brasil com rotas -->
<svg class="illustration" width="200" height="190" viewBox="0 0 200 190" xmlns="http://www.w3.org/2000/svg">
  <!-- Fundo mapa estilizado -->
  <ellipse cx="100" cy="95" rx="72" ry="82" fill="#fdf1f4" stroke="#DB99AD" stroke-width="2"/>
  <!-- Forma simplificada do Brasil -->
  <path d="M100 22 C120 22 138 34 142 52 C148 68 140 78 148 92 C155 106 148 122 138 130 C128 140 115 145 100 148 C85 145 72 140 62 130 C52 122 45 106 52 92 C60 78 52 68 58 52 C62 34 80 22 100 22Z" fill="#f0d5dd" stroke="#BF4C70" stroke-width="2"/>
  <!-- Ponto Manaus (AM - Norte) -->
  <circle cx="80" cy="65" r="5" fill="#A50033"/>
  <text x="68" y="57" font-family="Trebuchet MS,sans-serif" font-size="9" fill="#A50033" font-weight="bold">MAO</text>
  <!-- Ponto São Paulo (SE) -->
  <circle cx="115" cy="122" r="5" fill="#A50033"/>
  <text x="118" y="130" font-family="Trebuchet MS,sans-serif" font-size="9" fill="#A50033" font-weight="bold">GRU</text>
  <!-- Linha de rota tracejada -->
  <line x1="80" y1="65" x2="115" y2="122" stroke="#A50033" stroke-width="2" stroke-dasharray="5,3"/>
  <!-- Avião no meio da rota -->
  <text x="90" y="96" font-family="sans-serif" font-size="16">✈</text>
  <!-- Preço tag -->
  <rect x="55" y="148" width="90" height="22" rx="4" fill="#A50033"/>
  <text x="100" y="163" font-family="Trebuchet MS,sans-serif" font-size="11" fill="white" text-anchor="middle" font-weight="bold">Preços variáveis</text>
</svg>

<div class="slide-header">
  <div class="section-label">Seção 02</div>
  <h1>Contexto</h1>
</div>

<div class="slide-body">
  <p class="lead">Por que esse problema é relevante?</p>
  <ul>
    <li><strong>O Brasil é um país de dimensões continentais</strong> — voar é muitas vezes a única opção prática.</li>
    <li><strong>Rotas como Manaus → São Paulo</strong> cobram preços altamente variáveis, dependendo do dia e da antecedência.</li>
    <li><strong>Ferramentas nativas do Google Flights</strong> e apps de viagem não notificam proativamente com base em critérios personalizados.</li>
    <li><strong>O avanço da automação (RPA)</strong> permite criar agentes que executam tarefas repetitivas no lugar do usuário.</li>
  </ul>
</div>

---

<!-- _class: content -->

<!-- Ilustração SVG: fluxo do bot -->
<svg class="illustration" width="195" height="200" viewBox="0 0 195 200" xmlns="http://www.w3.org/2000/svg">
  <!-- Robô -->
  <rect x="72" y="8" width="52" height="44" rx="8" fill="#fdf1f4" stroke="#BF4C70" stroke-width="2"/>
  <circle cx="88" cy="26" r="5" fill="#A50033"/>
  <circle cx="108" cy="26" r="5" fill="#A50033"/>
  <rect x="84" y="36" width="28" height="5" rx="2" fill="#DB99AD"/>
  <rect x="92" y="52" width="14" height="10" fill="#BF4C70"/>
  <!-- Seta para baixo -->
  <line x1="99" y1="62" x2="99" y2="76" stroke="#A50033" stroke-width="2"/>
  <polygon points="99,80 93,70 105,70" fill="#A50033"/>
  <!-- Caixa Google Flights -->
  <rect x="58" y="82" width="82" height="24" rx="5" fill="#fdf1f4" stroke="#DB99AD" stroke-width="1.5"/>
  <text x="99" y="98" font-family="Trebuchet MS,sans-serif" font-size="10" fill="#1E0A0A" text-anchor="middle">Google Flights</text>
  <!-- Seta -->
  <line x1="99" y1="106" x2="99" y2="118" stroke="#A50033" stroke-width="2"/>
  <polygon points="99,122 93,112 105,112" fill="#A50033"/>
  <!-- Caixa extração -->
  <rect x="52" y="124" width="94" height="24" rx="5" fill="#fdf1f4" stroke="#DB99AD" stroke-width="1.5"/>
  <text x="99" y="140" font-family="Trebuchet MS,sans-serif" font-size="10" fill="#1E0A0A" text-anchor="middle">Extrai preços</text>
  <!-- Seta -->
  <line x1="99" y1="148" x2="99" y2="160" stroke="#A50033" stroke-width="2"/>
  <polygon points="99,164 93,154 105,154" fill="#A50033"/>
  <!-- Caixa email -->
  <rect x="52" y="166" width="94" height="24" rx="5" fill="#A50033"/>
  <text x="99" y="182" font-family="Trebuchet MS,sans-serif" font-size="10" fill="white" text-anchor="middle" font-weight="bold">✉ Notifica por e-mail</text>
</svg>

<div class="slide-header">
  <div class="section-label">Seção 03</div>
  <h1>Solução</h1>
</div>

<div class="slide-body">
  <p class="lead">Robô de monitoramento de passagens com alertas automáticos</p>
  <p class="lead" style="font-size:13px;margin-bottom:6px;">O bot realiza o seguinte fluxo de forma autônoma:</p>
  <ul>
    <li><strong>Carrega as configurações</strong> (origem, destino, data, intervalo de busca)</li>
    <li><strong>Abre o Google Flights</strong> automaticamente (com ou sem interface gráfica visível)</li>
    <li><strong>Extrai os resultados</strong> de voos disponíveis: preço, companhia aérea e escalas</li>
    <li><strong>Aplica a regra de negócio</strong> — filtra e ordena por menor preço</li>
    <li><strong>Notifica por e-mail</strong> com relatório dos voos encontrados</li>
    <li><strong>Salva evidências</strong> em arquivo CSV e logs</li>
    <li><strong>Repete automaticamente</strong> a cada intervalo configurado</li>
  </ul>
</div>

---

<!-- _class: content -->

<div class="slide-header">
  <div class="section-label">Seção 04</div>
  <h1>Tecnologias</h1>
</div>

<div class="slide-body">

<!-- Ilustração SVG: engrenagens e código -->
<svg style="float:right;margin:0 0 10px 20px" width="175" height="155" viewBox="0 0 175 155" xmlns="http://www.w3.org/2000/svg">
  <!-- Engrenagem grande -->
  <circle cx="70" cy="70" r="34" fill="none" stroke="#DB99AD" stroke-width="3" stroke-dasharray="8,4"/>
  <circle cx="70" cy="70" r="20" fill="#fdf1f4" stroke="#BF4C70" stroke-width="2"/>
  <text x="70" y="75" font-family="Trebuchet MS,sans-serif" font-size="12" fill="#A50033" text-anchor="middle" font-weight="bold">Python</text>
  <!-- Engrenagem menor -->
  <circle cx="128" cy="42" r="22" fill="none" stroke="#DB99AD" stroke-width="2.5" stroke-dasharray="6,3"/>
  <circle cx="128" cy="42" r="13" fill="#fdf1f4" stroke="#BF4C70" stroke-width="1.5"/>
  <text x="128" y="46" font-family="Trebuchet MS,sans-serif" font-size="9" fill="#A50033" text-anchor="middle" font-weight="bold">Selenium</text>
  <!-- Engrenagem menor 2 -->
  <circle cx="130" cy="105" r="20" fill="none" stroke="#DB99AD" stroke-width="2.5" stroke-dasharray="6,3"/>
  <circle cx="130" cy="105" r="11" fill="#fdf1f4" stroke="#BF4C70" stroke-width="1.5"/>
  <text x="130" y="109" font-family="Trebuchet MS,sans-serif" font-size="8" fill="#A50033" text-anchor="middle" font-weight="bold">PySide6</text>
  <!-- Linhas de conexão -->
  <line x1="90" y1="56" x2="110" y2="48" stroke="#DB99AD" stroke-width="1.5" stroke-dasharray="3,2"/>
  <line x1="90" y1="84" x2="112" y2="96" stroke="#DB99AD" stroke-width="1.5" stroke-dasharray="3,2"/>
  <!-- Label email -->
  <rect x="8" y="128" width="70" height="18" rx="4" fill="#A50033"/>
  <text x="43" y="141" font-family="Trebuchet MS,sans-serif" font-size="9" fill="white" text-anchor="middle">✉ Gmail/SMTP</text>
  <!-- Label pandas -->
  <rect x="88" y="128" width="70" height="18" rx="4" fill="#BF4C70"/>
  <text x="123" y="141" font-family="Trebuchet MS,sans-serif" font-size="9" fill="white" text-anchor="middle">📊 Pandas/CSV</text>
</svg>

<p class="lead">O projeto foi desenvolvido inteiramente em <strong>Python 3.11+</strong>, combinando ferramentas modernas de automação e interface.</p>
<ul>
  <li>Para a <strong>automação web</strong>, utilizamos o <strong>BotCity Framework + Selenium</strong>, que controla o Chrome programaticamente — abrindo páginas e extraindo dados via JavaScript.</li>
  <li>As <strong>notificações são enviadas por e-mail</strong> (Gmail/SMTP), alertando o usuário sempre que uma busca é concluída. Resultados salvos em <strong>CSV com Pandas</strong>.</li>
  <li>O <strong>BotCity Maestro SDK</strong> possibilita orquestração em nuvem e agendamento remoto de execuções.</li>
  <li>Para uso visual, o projeto conta com <strong>interface gráfica desktop em PySide6 (Qt)</strong>. Configurações por arquivo <code>.env</code> com python-dotenv.</li>
</ul>
</div>

---

<!-- _class: demo -->

<!-- Header reutiliza a mesma estrutura de content -->
<div class="slide-header" style="padding:18px 52px 0 52px;flex-shrink:0">
  <div class="section-label" style="font-size:11px;font-weight:700;color:#BF4C70;letter-spacing:0.05em;text-transform:uppercase;margin-bottom:4px;">Seção 05</div>
  <h1 style="font-size:28px;font-weight:400;color:#1E0A0A;margin:0;padding:0 0 8px 0;border:none;border-bottom:2.5px solid #DB99AD;display:inline-block;min-width:200px;font-family:'Trebuchet MS',sans-serif;">Demonstração</h1>
</div>

<div class="demo-grid">

  <div class="demo-col">
    <h3>O que será mostrado</h3>
    <ul>
      <li><strong>Interface Gráfica (GUI)</strong> — config de origem, destino e data</li>
      <li><strong>Execução do bot</strong> — Chrome abrindo o Google Flights</li>
      <li><strong>Extração dos resultados</strong> — preços, cias e escalas ao vivo</li>
      <li><strong>Relatório gerado</strong> — e-mail enviado e CSV salvo</li>
      <li><strong>Monitor periódico</strong> — vigilância contínua</li>
    </ul>
  </div>

  <div class="demo-col">
    <h3>Exemplo de resultado</h3>
    <div class="demo-code">
Origem:  Manaus (MAO)<br>
Destino: São Paulo (GRU)<br>
Data:    2026-05-20<br>
─────────────────────────────<br>
✈  R$ 689,90  LATAM  Direto<br>
✈  R$ 712,00  GOL    1 escala<br>
✈  R$ 834,50  Azul   1 escala<br>
─────────────────────────────<br>
📧 Notificação enviada!<br>
💾 Salvo em: resultados.csv
    </div>
    <!-- SVG: badge "ao vivo" -->
    <div style="margin-top:10px;display:flex;align-items:center;gap:8px;">
      <svg width="12" height="12" viewBox="0 0 12 12"><circle cx="6" cy="6" r="6" fill="#A50033"/><circle cx="6" cy="6" r="3" fill="white"/></svg>
      <span style="font-size:11px;color:#A50033;font-family:'Trebuchet MS',sans-serif;font-weight:700;">Execução ao vivo durante a apresentação</span>
    </div>
  </div>

</div>

---

<!-- _class: cover -->
<!-- _paginate: false -->

<img src="./assets/image2.png" alt="AX Academy" style="position:absolute;top:50%;left:50%;transform:translate(-50%,-65%);width:240px;opacity:0.95;">

<div style="position:absolute;top:50%;left:50%;transform:translate(-50%,-10%);text-align:center;">
  <div style="font-size:32px;font-weight:700;color:white;font-family:'Trebuchet MS',sans-serif;">Obrigado!</div>
  <div style="font-size:18px;color:rgba(255,255,255,0.9);font-family:'Trebuchet MS',sans-serif;margin-top:8px;">Dúvidas?</div>
  <div style="margin-top:18px;font-size:13px;color:rgba(255,255,255,0.8);font-family:'Trebuchet MS',sans-serif;">
    romulo.lira@ufam.edu.br
  </div>
</div>
