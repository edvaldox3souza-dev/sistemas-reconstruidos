import re

# Tradução PT-BR aplicada a tudo que é construído (regra do Leandro, 22/12/2026).
# Ordem: frases longas primeiro. Nomes próprios de pessoas/empresas/produtos são mantidos.
TRADUCOES = [
 # títulos dos sistemas
 ("Employee Management System","Sistema de Gestão de Funcionários"),
 ("Product Management Studio","Estúdio de Gestão de Produtos"),
 ("Financial Management Center","Centro de Gestão Financeira"),
 ("Finance Suite","Suíte Financeira"),("FINANCE SUITE","SUÍTE FINANCEIRA"),
 ("Vendor Management Portal","Portal de Gestão de Fornecedores"),
 ("VMP · Vendor Management","VMP · Gestão de Fornecedores"),
 ("Campaign Management Suite","Suíte de Gestão de Campanhas"),
 ("Fleet Management System","Sistema de Gestão de Frotas"),
 ("Document Management Hub","Central de Gestão de Documentos"),
 ("Risk Management Center","Centro de Gestão de Riscos"),("RISK MGMT","GESTÃO DE RISCOS"),
 ("Warehouse Management Control","Controle de Gestão de Armazém"),
 ("Learning Management System","Sistema de Gestão de Aprendizagem"),
 # subtítulos
 ("Welcome back, Spencer · Today is October 9, 2024","Bem-vindo de volta, Spencer · Hoje é 9 de outubro de 2024"),
 ("Plan, track, and manage product development across initiatives","Planeje, acompanhe e gerencie o desenvolvimento de produtos entre iniciativas"),
 ("Welcome back, Spencer — here's your financial overview · October 2024","Bem-vindo de volta, Spencer — aqui está seu resumo financeiro · outubro de 2024"),
 ("Dashboard · Vendors, contracts, invoices and compliance","Painel · Fornecedores, contratos, faturas e conformidade"),
 ("Monitor and manage your campaigns · Last updated Oct 9, 2026 at 09:42 AM","Monitore e gerencie suas campanhas · Atualizado em 9 de out. de 2026 às 09:42"),
 ("Search vehicles, drivers, routes… · System Online v2.4.1","Buscar veículos, motoristas, rotas… · Sistema Online v2.4.1"),
 ("Manage, organize, and collaborate on documents · 124 total files · Updated just now","Gerencie, organize e colabore em documentos · 124 arquivos no total · Atualizado agora"),
 ("Monitor · Assess · Mitigate · Report","Monitorar · Avaliar · Mitigar · Relatar"),
 ("Administrator · Spencer","Administrador · Spencer"),
 ("Welcome back, Spencer!","Bem-vindo de volta, Spencer!"),
 ("Here is your learning platform overview for today — October 9, 2026","Aqui está o resumo da sua plataforma de aprendizagem de hoje — 9 de outubro de 2026"),
 ("Overview","Visão Geral"),
 # menus
 ("Dashboard","Painel"),("Employees","Funcionários"),("Attendance","Presença"),("Payroll","Folha de Pagamento"),
 ("Performance","Desempenho"),("Departments","Departamentos"),("Reports","Relatórios"),("Settings","Configurações"),
 ("Products","Produtos"),("Roadmap","Roteiro"),("Features","Recursos"),("Sprints","Sprints"),
 ("Feedback","Avaliações"),("Analytics","Análises"),
 ("Revenue","Receita"),("Expenses","Despesas"),("Invoices","Faturas"),("Transactions","Transações"),
 ("Budgets","Orçamentos"),("Vendors","Fornecedores"),("Contracts","Contratos"),("Compliance","Conformidade"),
 ("Payments","Pagamentos"),("Campaigns","Campanhas"),("Audiences","Públicos"),("Creatives","Criativos"),
 ("Budget","Orçamento"),("Leads","Leads"),("Vehicles","Veículos"),("Drivers","Motoristas"),("Routes","Rotas"),
 ("Maintenance","Manutenção"),("Fuel","Combustível"),("Documents","Documentos"),("Folders","Pastas"),
 ("Shared","Compartilhados"),(">Recent<",">Recentes<"),('"Recent"','"Recentes"'),("Trash","Lixeira"),("Workflows","Fluxos de Trabalho"),
 ("Risks","Riscos"),("Incidents","Incidentes"),("Assessments","Avaliações de Risco"),("Controls","Controles"),
 ("Inventory","Estoque"),("Inbound","Entradas"),("Outbound","Saídas"),("Locations","Locais"),("Picking","Separação"),
 ("Courses","Cursos"),("Students","Alunos"),("Instructors","Instrutores"),("Assignments","Atividades"),
 ("Certificates","Certificados"),
 # botões / ações
 ("Add Employee","Adicionar Funcionário"),("New Product","Novo Produto"),("New Transaction","Nova Transação"),
 ("Add Vendor","Adicionar Fornecedor"),("Create Campaign","Criar Campanha"),("Add Vehicle","Adicionar Veículo"),
 ("Upload","Enviar"),("Add Risk","Adicionar Risco"),("Add Item","Adicionar Item"),("Add Course","Adicionar Curso"),
 ("Export CSV","Exportar CSV"),("↓ Export","↓ Exportar"),("Cancel","Cancelar"),("Save","Salvar"),
 ("Log out","Sair"),("Help &amp; Support","Ajuda e Suporte"),("Help & Support","Ajuda e Suporte"),
 ("Support","Suporte"),("Admin · Online","Administrador · Online"),("v2.4 · Admin","v2.4 · Administrador"),
 ("Notifications","Notificações"),("Action","Ação"),("Module","Módulo"),
 # buscas
 ("Search employees…","Buscar funcionários…"),("Search products…","Buscar produtos…"),
 ("Search transactions, invoices…","Buscar transações, faturas…"),("Search vendors…","Buscar fornecedores…"),
 ("Search campaigns…","Buscar campanhas…"),("Search vehicles, drivers, routes…","Buscar veículos, motoristas, rotas…"),
 ("Search files, folders, tags…","Buscar arquivos, pastas, etiquetas…"),("Search risks…","Buscar riscos…"),
 ("Search inventory…","Buscar estoque…"),("Search courses, students…","Buscar cursos, alunos…"),
 # KPIs e textos sistema 1
 ("Total Employees","Total de Funcionários"),("Active Now","Ativos Agora"),("Avg Attendance","Presença Média"),
 ("Payroll Budget","Orçamento da Folha"),("this month","neste mês"),("on time","no horário"),
 ("from yesterday","em relação a ontem"),("vs last week","vs. semana passada"),
 ("Monthly Attendance Trend","Tendência Mensal de Presença"),("Last 6 months · Updated today","Últimos 6 meses · Atualizado hoje"),
 ("Attendance %","Presença %"),("Department Distribution","Distribuição por Departamento"),
 ("By headcount · 142 employees","Por número de pessoas · 142 funcionários"),
 ("Recent Employees","Funcionários Recentes"),("View all employees","Ver todos os funcionários"),
 ("employees","funcionários"),("Payroll budget","Orçamento da folha"),
 ("Engineering","Engenharia"),("Sales","Vendas"),("Design","Design"),("Operations","Operações"),
 ("Employee","Funcionário"),("Department","Departamento"),("Status","Status"),("Join Date","Data de Admissão"),
 ("Active","Ativo"),("On Leave","Em Licença"),("Inactive","Inativo"),("Excellent","Excelente"),("Good","Bom"),
 ("Full name","Nome completo"),
 # sistema 2
 ("Product Roadmap","Roteiro do Produto"),("Total Products","Total de Produtos"),("In Progress","Em Andamento"),
 ("Completed","Concluído"),("due this month","vencem neste mês"),("on target","dentro da meta"),
 ("Roadmap Timeline","Linha do Tempo do Roteiro"),("Quarter View","Visão por Trimestre"),
 ("Key Milestones","Marcos Principais"),("Beta Release","Lançamento Beta"),("Public Launch","Lançamento Público"),
 ("Enterprise SSO","SSO Corporativo"),("On track","No prazo"),("Planned","Planejado"),("Milestone","Marco"),
 ("Iniciativas do roadmap","Iniciativas do roteiro"),("Product","Produto"),("Owner","Responsável"),
 ("Progress","Progresso"),("Due","Prazo"),("Product name","Nome do produto"),
 # sistema 3
 ("Total Revenue","Receita Total"),("Total Expenses","Despesas Totais"),("Net Profit","Lucro Líquido"),
 ("Outstanding Invoices","Faturas em Aberto"),("vs. last month","vs. mês passado"),("Profit margin","Margem de lucro"),
 ("pending","pendentes"),("+6 new","+6 novas"),("Revenue vs Expenses","Receita vs. Despesas"),
 ("Last 6 Months","Últimos 6 Meses"),("Recent Transactions","Transações Recentes"),
 ("Budget Allocation","Alocação do Orçamento"),("Marketing","Marketing"),("Overhead","Custos Fixos"),
 ("Last updated today at 09:42 AM · Auto-refresh on · Export data","Atualizado hoje às 09:42 · Atualização automática ligada · Exportar dados"),
 ("Auto-refresh on · Export data","Atualização automática ligada · Exportar dados"),
 ("Invoice","Fatura"),("Subscription · Cloud Hosting","Assinatura · Hospedagem em Nuvem"),
 ("Design Studio","Estúdio de Design"),("Payroll · Team Salaries","Folha · Salários da Equipe"),
 ("Paid","Pago"),("Pending","Pendente"),("Transaction","Transação"),("Category","Categoria"),
 ("Amount","Valor"),("Date","Data"),("revenue","receita"),
 ("Recent Transactions da foto, em tabela buscável","Transações recentes da foto, em tabela buscável"),
 # sistema 4
 ("Total Vendors","Total de Fornecedores"),("Active Contracts","Contratos Ativos"),
 ("Pending Invoices","Faturas Pendentes"),("Compliance Score","Índice de Conformidade"),
 ("expiring soon","vencendo em breve"),("due","a vencer"),("from last quarter","vs. trimestre passado"),
 ("Vendors Overview","Visão Geral de Fornecedores"),("All Categories","Todas as Categorias"),
 ("Showing 1–5 of 128 vendors","Mostrando 1–5 de 128 fornecedores"),
 ("Office & Facilities","Escritório e Instalações"),("IT & Software","TI e Software"),
 ("Security Services","Serviços de Segurança"),("Packaging & Logistics","Embalagem e Logística"),
 ("Vendor","Fornecedor"),("Rating","Avaliação"),("Total Spend","Gasto Total"),("Renewal","Renovação"),
 ("Pending Review","Em Revisão"),("Expired","Expirado"),("Vendor name","Nome do fornecedor"),
 # sistema 5
 ("Active Campaigns","Campanhas Ativas"),("Total Spend","Gasto Total"),
 ("from last week","vs. semana passada"),("vs last month","vs. mês passado"),("clicks","cliques"),
 ("Conversions","Conversões"),("Campaign Performance","Desempenho das Campanhas"),
 ("Impressions & Conversions · Past 30 days","Impressões e Conversões · Últimos 30 dias"),
 ("Impressions","Impressões"),("Audience Breakdown","Distribuição do Público"),("By Age Group","Por Faixa Etária"),
 ("Recent Campaigns","Campanhas Recentes"),("Latest campaign activity","Atividade recente das campanhas"),
 ("Summer Product Launch","Lançamento de Produto de Verão"),("Holiday Sale Prep","Preparação da Promoção de Fim de Ano"),
 ("Brand Awareness Q4","Reconhecimento de Marca T4"),("Campaign","Campanha"),("Spend","Gasto"),
 ("Scheduled","Agendada"),("Paused","Pausada"),("Campaign name","Nome da campanha"),
 # sistema 6
 ("Active Vehicles","Veículos Ativos"),("Active Drivers","Motoristas Ativos"),("On Route","Em Rota"),
 ("Fuel Usage","Consumo de Combustível"),("today","hoje"),("scheduled","agendados"),
 ("Vehicle Tracking Overview","Visão Geral de Rastreamento"),("Vehicles Active — Last 7 Days","Veículos Ativos — Últimos 7 Dias"),
 ("Peak activity: Friday 14:30 — 38 vehicles","Pico de atividade: sexta 14:30 — 38 veículos"),
 ("Fleet Status","Status da Frota"),("Idle","Parado"),("vehicles","veículos"),("Vehicles","Veículos"),
 ("Recent Alerts","Alertas Recentes"),("Fleet alerts","Alertas da frota"),
 ("Live Vehicle Map","Mapa de Veículos ao Vivo"),("vehicles currently tracked — live","veículos rastreados agora — ao vivo"),
 ("Maintenance due in 2 days","Manutenção vence em 2 dias"),("Route delayed (+15min)","Rota atrasada (+15min)"),
 ("Fuel refilled 180L","Combustível reabastecido 180L"),("Vehicle","Veículo"),("Driver","Motorista"),
 ("Note","Observação"),("Route","Rota"),
 ("Veículos citados nos alertas e KPIs da foto","Veículos citados nos alertas e indicadores da foto"),
 # sistema 7
 ("Total Documents","Total de Documentos"),("Storage Used","Armazenamento Usado"),("used","usado"),
 ("free","livres"),("Shared with Me","Compartilhados Comigo"),("new shares","novos compartilhamentos"),
 ("collaborators","colaboradores"),("Active Workflows","Fluxos Ativos"),("awaiting approval","aguardando aprovação"),
 ("running","em execução"),("Recent Files","Arquivos Recentes"),("Storage Usage","Uso de Armazenamento"),
 ("Confidential","Confidencial"),(">Finance<",">Finanças<"),('"Finance"','"Finanças"'),("Assets","Ativos"),("Notes","Notas"),
 ("Modified","Modificado"),("yesterday","ontem"),("week","semana"),
 (">Document<",">Documento<"),('"Document"','"Documento"'),("Type","Tipo"),("Tag","Etiqueta"),("Size","Tamanho"),
 ("Recent Files da foto, em tabela buscável","Arquivos recentes da foto, em tabela buscável"),
 ("Grid / List","Grade / Lista"),
 # sistema 8
 ("Total Risks","Total de Riscos"),("High Risk","Risco Alto"),("Mitigated","Mitigado"),("Open","Abertos"),
 ("overdue","atrasados"),("Risk Matrix","Matriz de Riscos"),("Severity × Priority","Gravidade × Prioridade"),
 ("Severity → Priority","Gravidade → Prioridade"),("Low Risk","Risco Baixo"),("Moderate","Moderado"),
 ("Critical","Crítico"),("Risk Trend (Last 30 Days)","Tendência de Riscos (Últimos 30 Dias)"),
 ("Peak: 18 on Oct 12 · Down 22%","Pico: 18 em 12 de out. · Queda de 22%"),
 ("Risks by Category","Riscos por Categoria"),("Cybersecurity","Cibersegurança"),("Operational","Operacional"),
 ("Financial","Financeiro"),("Reputational","Reputacional"),
 ("Recent Risk Activity","Atividade Recente de Riscos"),
 ("Data breach risk - Cloud storage exposed","Risco de vazamento de dados - Armazenamento em nuvem exposto"),
 ("Vendor compliance lapsed - Contract #2847","Conformidade de fornecedor vencida - Contrato nº 2847"),
 ("Phishing attempt blocked - Email filter updated","Tentativa de phishing bloqueada - Filtro de e-mail atualizado"),
 ("Assigned to","Responsável"),("IT Security","Segurança de TI"),("When","Quando"),("Priority","Prioridade"),
 ("High","Alto"),("Medium","Médio"),("Low","Baixo"),("Today","Hoje"),("Yesterday","Ontem"),("Resolved","Resolvido"),
 ("Risk description","Descrição do risco"),("Level","Nível"),("Risk","Risco"),
 # sistema 9
 ("Total Inventory","Estoque Total"),("Low Stock Alerts","Alertas de Estoque Baixo"),
 ("Requires attention","Requer atenção"),("Today's Movement","Movimentação de Hoje"),
 ("Stock Levels","Níveis de Estoque"),("See all","Ver tudo"),("Warehouse Map View","Mapa do Armazém"),
 ("Layers","Camadas"),("In Stock","Em Estoque"),("Low Stock","Estoque Baixo"),("Outbound Ready","Pronto para Saída"),
 ("Zone A","Zona A"),("Zone B","Zona B"),("Receiving","Recebimento"),("Shipping","Expedição"),
 ("Loading Dock","Doca de Carga"),("Electronics","Eletrônicos"),("Apparel","Vestuário"),
 ("Perishables","Perecíveis"),("Raw Materials","Matérias-Primas"),("units","unidades"),
 ("Updated 2 minutes ago · 4 warehouses","Atualizado há 2 minutos · 4 armazéns"),
 ("4 warehouses","4 armazéns"),("Updated 2 minutes ago","Atualizado há 2 minutos"),
 ("Item / Pallet","Item / Palete"),("Stock Level","Nível de Estoque"),("Units","Unidades"),("Other","Outro"),
 ("Pallets do Stock Levels da foto","Paletes dos níveis de estoque da foto"),
 # sistema 10
 ("TOTAL STUDENTS","TOTAL DE ALUNOS"),("ACTIVE COURSES","CURSOS ATIVOS"),("COMPLETION RATE","TAXA DE CONCLUSÃO"),
 ("INSTRUCTORS","INSTRUTORES"),("New this month","Novos neste mês"),("New instructors","Novos instrutores"),
 ("Course Progress","Progresso dos Cursos"),("Cursos em andamento","Cursos em andamento"),
 ("students","alunos"),("Intermediate","Intermediário"),("Advanced","Avançado"),("Beginner","Iniciante"),
 ("Student Stats","Estatísticas de Alunos"),("Total Students","Total de Alunos"),
 ("Recent Assignments","Atividades Recentes"),("View All","Ver Tudo"),
 ("React Development Assignment","Atividade de Desenvolvimento React"),
 ("Database Design Quiz","Questionário de Design de Banco de Dados"),
 ("Machine Learning Lab","Laboratório de Aprendizado de Máquina"),
 ("Assignment","Atividade"),("Submissions","Envios"),("submissions","envios"),
 ("Assignment name","Nome da atividade"),
 # datas / meses / dias
 ("Jan 12, 2024","12 de jan. de 2024"),("Mar 3, 2024","3 de mar. de 2024"),
 ("Nov 20, 2023","20 de nov. de 2023"),("Feb 15, 2024","15 de fev. de 2024"),
 ("Jan 15, 2025","15 de jan. de 2025"),("Jun 01, 2025","1º de jun. de 2025"),
 ("Aug 20, 2025","20 de ago. de 2025"),("Jan 22, 2026","22 de jan. de 2026"),
 ("Nov 30, 2025","30 de nov. de 2025"),("Feb 05, 2026","5 de fev. de 2026"),
 ("Oct 10, 2025","10 de out. de 2025"),("Oct 14, 14:05","14 de out., 14:05"),
 ("Oct 10","10 de out."),("Oct 09","9 de out."),("Oct 08","8 de out."),("Oct 07","7 de out."),
 ("Due Oct 12","Vence 12 de out."),("Due Oct 7","Vence 7 de out."),("Due Oct 15","Vence 15 de out."),
 ("Sep 10","10 de set."),("Sep 15","15 de set."),("Sep 20","20 de set."),("Sep 25","25 de set."),
 ("Sep 30","30 de set."),("Oct 5","5 de out."),("Oct 9","9 de out."),
 ('"Jan"','"jan."'),('"Feb"','"fev."'),('"Mar"','"mar."'),('"Apr"','"abr."'),('"May"','"mai."'),
 ('"Jun"','"jun."'),('"Jul"','"jul."'),('"Aug"','"ago."'),('"Sep"','"set."'),('"Oct"','"out."'),
 (">Jan<",">jan.<"),(">Feb<",">fev.<"),(">Mar<",">mar.<"),(">Apr<",">abr.<"),(">May<",">mai.<"),
 (">Jun<",">jun.<"),(">Sep<",">set.<"),(">Oct<",">out.<"),
 (">Mon<",">seg.<"),(">Tue<",">ter.<"),(">Wed<",">qua.<"),(">Thu<",">qui.<"),(">Fri<",">sex.<"),
 (">Sat<",">sáb.<"),(">Sun<",">dom.<"),
 ("Q4 2024","T4 2024"),("Q1 2025","T1 2025"),("Q2 2025","T2 2025"),("Q3 2025","T3 2025"),
 ("Dec 2024","dez. 2024"),("Jan–Mar 2025","jan.–mar. 2025"),("Apr–Jun 2025","abr.–jun. 2025"),
 ("Jul–Sep 2025","jul.–set. 2025"),("Week 1","Semana 1"),("Week 2","Semana 2"),
 ("Week 3","Semana 3"),("Week 4","Semana 4"),("Week","Semana"),
 ("2h ago","há 2h"),("4h ago","há 4h"),("6h ago","há 6h"),("2h atrás","há 2h"),
 ("October 2024","outubro de 2024"),
 ("HR","RH"),("R&amp;D","P&amp;D"),('"R&D"','"P&D"'),
 # genéricos finais (curtos, por último)
 ("MENU","MENU"),
]

def _localizar_numeros(texto):
    # Formato numérico PT-BR (ciclo noturno 23/12/2026 2h — dados/CSV).
    # Padrões cirúrgicos: não tocar SVG (stroke-width="1.8", path "7 3.5"),
    # versões (v2.4.1, v3.0) nem rgba(120,140,180,.25).
    # Moeda abreviada: $12.4k -> R$ 12,4 mil ; $248k -> R$ 248 mil
    texto = re.sub(r"\$(\d+)\.(\d+)k\b", r"R$ \1,\2 mil", texto)
    texto = re.sub(r"\$(\d+)k\b", r"R$ \1 mil", texto)
    # Moeda completa: $84,200 -> R$ 84.200 ; $199.00 -> R$ 199,00
    def moeda(m):
        inteiro = m.group(1).replace(",", ".")
        return "R$ " + inteiro + ("," + m.group(2) if m.group(2) else "")
    texto = re.sub(r"\$(\d{1,3}(?:,\d{3})+|\d+)(?:\.(\d{2}))?\b", moeda, texto)
    # Milhares sem moeda: 1,248 -> 1.248 ; 1,240L -> 1.240L
    # (lookbehind protege rgba(120,140,...) e decimais já com vírgula)
    texto = re.sub(r"(?<![\d.,(])(\d{1,3}),(\d{3})(?!\d)", r"\1.\2", texto)
    # Percentual decimal: 12.4% -> 12,4%
    texto = re.sub(r"(?<![\w.])(\d+)\.(\d+)%", r"\1,\2%", texto)
    # Abreviado sem moeda: 34.2k -> 34,2 mil
    texto = re.sub(r"(?<![\w.])(\d+)\.(\d+)k\b", r"\1,\2 mil", texto)
    # Decimal com unidade: 34.2 GB -> 34,2 GB ; 14.5h -> 14,5h
    texto = re.sub(r"(?<![\w.])(\d+)\.(\d+)(\s?(?:GB|MB|KB|h)\b)", r"\1,\2\3", texto)
    # Avaliação: 4.8 (132) -> 4,8 (132)
    texto = re.sub(r"(?<![\w.])(\d)\.(\d)(\s\()", r"\1,\2\3", texto)
    return texto

_EXATO_CACHE = {}
def _exato():
    # Mapa de frases inteiras (sem os invólucros >…< / "…" usados para
    # casar só texto visível): "Recent" -> "Recentes", "Jan" -> "jan.".
    if _EXATO_CACHE.get("n") != len(TRADUCOES):
        _EXATO_CACHE.clear()
        _EXATO_CACHE["n"] = len(TRADUCOES)
        _EXATO_CACHE["map"] = {en.strip('><"'): pt.strip('><"') for en, pt in TRADUCOES}
    return _EXATO_CACHE["map"]

def traduzir(texto):
    # Texto inteiro igual a uma entrada: traduz direto (nó de texto HTML,
    # valor de atributo de texto ou valor do CFG).
    nucleo = texto.strip()
    if nucleo and nucleo in _exato():
        ini = texto[:len(texto) - len(texto.lstrip())]
        fim = texto[len(texto.rstrip()):]
        return ini + _localizar_numeros(_exato()[nucleo]) + fim
    for en, pt in sorted(TRADUCOES, key=lambda x: -len(x[0])):
        if en and en[-1].isalpha():
            # Não retraduzir dentro de palavra maior já traduzida
            # (ex.: "Progress" dentro de "Progresso" gerava "Progressoo").
            texto = re.sub(re.escape(en) + r"(?![a-zà-ÿ])", pt.replace("\\", "\\\\"), texto)
        else:
            texto = texto.replace(en, pt)
    return _localizar_numeros(texto)

# Chaves do CFG que são identificadores de código, nunca texto visível:
# traduzir "key": "due" para "a vencer" esvaziava a coluna inteira
# (o registro guarda "due"), e "view"/"slug" quebrariam a navegação.
_CHAVES_CODIGO = {"key", "slug", "view"}

def traduzir_obj(obj):
    if isinstance(obj, str):
        return _exato().get(obj, traduzir(obj))
    if isinstance(obj, list): return [traduzir_obj(x) for x in obj]
    if isinstance(obj, dict):
        return {k: (v if k in _CHAVES_CODIGO else traduzir_obj(v)) for k, v in obj.items()}
    return obj

# Atributos cujo valor é texto para a pessoa (e para leitor de tela).
_ATTRS_TEXTO = ("placeholder", "title", "aria-label", "alt", "content")
_TAG_RE = re.compile(r"""<(?:[^>"']|"[^"]*"|'[^']*')+>""")
_ATTR_RE = re.compile(r'\b(placeholder|title|aria-label|alt|content)="([^"]*)"')

def traduzir_html(pagina):
    """Traduz só o texto visível de uma página: nós de texto e atributos
    de texto. Nunca toca código dentro das tags (id, class, onclick,
    data-k, style, path d= do SVG...). Antes, traduzir a página inteira
    como texto puro corrompia identificadores: id="statusFilter" virava
    "statusFiltrar" (filtro morto nos 18), data-k e paths de gráfico
    (M34,136 -> M34.136; 17.3h -> 17,3h) idem. Ciclo 23/12/2026 3h."""
    partes = _TAG_RE.split(pagina)
    tags = _TAG_RE.findall(pagina)
    saida = []
    for i, texto in enumerate(partes):
        saida.append(traduzir(texto) if texto.strip() else texto)
        if i < len(tags):
            tag = tags[i]
            if not tag.startswith("<!"):
                tag = _ATTR_RE.sub(
                    lambda m: m.group(1) + '="' + traduzir(m.group(2)) + '"', tag)
            saida.append(tag)
    return "".join(saida)

TRADUCOES += [
 ("Event Management Platform","Plataforma de Gestão de Eventos"),
 ("Order Management System","Sistema de Gestão de Pedidos"),
 ("Task Management System","Sistema de Gestão de Tarefas"),
 ("Asset Management Dashboard","Painel de Gestão de Ativos"),("Asset Management","Painel de Gestão de Ativos"),
 ("Project Management Hub","Central de Gestão de Projetos"),
 ("Client Management Suite","Suíte de Gestão de Clientes"),
 ("Content Management System","Sistema de Gestão de Conteúdo"),("CONTENT MANAGEMENT","GESTÃO DE CONTEÚDO"),
 ("Inventory Management Pro","Gestão de Estoque Pro"),
 ("Here's what's happening today","Veja o que está acontecendo hoje"),
 ("Search events, attendees…","Buscar eventos, participantes…"),
 ("Search orders, customers…","Buscar pedidos, clientes…"),
 ("Search tasks, projects…","Buscar tarefas, projetos…"),
 ("Search projects, tasks…","Buscar projetos, tarefas…"),
 ("Search clients, leads…","Buscar clientes, leads…"),
 ("Search content…","Buscar conteúdo…"),
 ("Search products, orders, suppliers…","Buscar produtos, pedidos, fornecedores…"),
 ("Events","Eventos"),("Attendees","Participantes"),("Tickets","Ingressos"),("Venues","Locais"),
 ("Sponsors","Patrocinadores"),("Orders","Pedidos"),("Customers","Clientes"),("Shipping","Envios"),
 ("Returns","Devoluções"),("My Tasks","Minhas Tarefas"),("Projects","Projetos"),("Calendar","Calendário"),
 ("Teams","Equipes"),("Time Tracking","Controle de Tempo"),("Assets","Ativos"),("Categories","Categorias"),
 ("Users","Usuários"),("Timeline","Linha do Tempo"),("Team","Equipe"),("Files","Arquivos"),
 ("Clients","Clientes"),("Support","Suporte"),("Posts","Publicações"),("Media","Mídia"),("Pages","Páginas"),
 ("Comments","Comentários"),("Stock","Estoque"),("Suppliers","Fornecedores"),("Warehouses","Armazéns"),
 ("Total Events","Total de Eventos"),("Tickets Sold","Ingressos Vendidos"),("Active Attendees","Participantes Ativos"),
 ("Ticket Sales","Vendas de Ingressos"),("Last 30 days","Últimos 30 dias"),("Peak","Pico"),
 ("Online Sales","Vendas Online"),("Onsite Sales","Vendas no Local"),("Discounted","Com Desconto"),
 ("Event Calendar","Calendário de Eventos"),("Upcoming Events","Próximos Eventos"),
 ("attendees","participantes"),(">Event<",">Evento<"),('"Event"','"Evento"'),("Venue","Local"),
 ("Add Event","Adicionar Evento"),("Add Order","Adicionar Pedido"),("Add Asset","Adicionar Ativo"),
 ("Add Client","Adicionar Cliente"),("New Task","Nova Tarefa"),("New Project","Novo Projeto"),
 ("New Post","Nova Publicação"),("New Order","Novo Pedido"),
 ("Total Orders","Total de Pedidos"),("Pending Shipments","Envios Pendentes"),
 ("since yesterday","desde ontem"),("Revenue Overview","Visão Geral da Receita"),
 ("Last 7 Days","Últimos 7 Dias"),("Average","Média"),("Recent Orders","Pedidos Recentes"),
 ("Last 6 transactions","Últimas 6 transações"),("Order ID","Nº do Pedido"),("Customer","Cliente"),
 ("Delivered","Entregue"),("Processing","Processando"),("Shipped","Enviado"),("Returned","Devolvido"),
 ("Wireless Headphones","Fones Sem Fio"),("Smart Watch Pro","Relógio Inteligente Pro"),
 ("Gaming Keyboard","Teclado Gamer"),("MacBook Sleeve","Capa para MacBook"),("Phone Charger","Carregador de Celular"),
 ("Pro Plan","Plano Pro"),("Upgrade to Pro","Assinar o Pro"),
 ("Total Tasks","Total de Tarefas"),("this week","nesta semana"),("Overdue","Atrasadas"),
 ("Kanban Board","Quadro Kanban"),("To Do","A Fazer"),("Done","Concluído"),("subtasks","subtarefas"),
 ("Design landing page UI","Design da interface da página inicial"),
 ("Research competitor apps","Pesquisar aplicativos concorrentes"),
 ("Copywriting for hero section","Texto para a seção principal"),
 ("Mobile app onboarding flow","Fluxo de boas-vindas do aplicativo"),
 ("Fix auth error bug","Corrigir erro de autenticação"),
 ("QA testing for payments","Testes de qualidade dos pagamentos"),
 ("Update documentation","Atualizar documentação"),
 ("Due today","Vence hoje"),("High priority","Alta prioridade"),
 ("Progress Overview","Visão Geral do Progresso"),("tasks completed","tarefas concluídas"),
 ("Remaining","Restantes"),("Weekly Analytics","Análises Semanais"),("increase vs last week","de aumento vs. semana passada"),
 ("Task","Tarefa"),("Tasks","Tarefas"),
 ("Monitor and manage your assets","Monitore e gerencie seus ativos"),("All locations","Todos os locais"),
 ("Total Assets","Total de Ativos"),("Active Assets","Ativos Ativos"),("In Maintenance","Em Manutenção"),
 ("Depreciation (YTD)","Depreciação (ano)"),("operational","operacionais"),("of total","do total"),
 ("vs last quarter","vs. trimestre passado"),("Asset Grid","Grade de Ativos"),("assets","ativos"),
 ("Filters","Filtros"),("Sort","Ordenar"),("View all","Ver tudo"),
 ("IT EQUIPMENT","EQUIPAMENTO DE TI"),("EQUIPMENT","EQUIPAMENTO"),("VEHICLE","VEÍCULO"),
 ("Floor","Andar"),("Purchased","Comprado em"),("Value","Valor"),("Condition","Condição"),
 ("Service due","Manutenção vencida"),("Mileage","Quilometragem"),
 ("Asset Lifecycle Overview","Visão Geral do Ciclo de Vida"),("Retired","Aposentado"),
 ("Depreciation by Category","Depreciação por Categoria"),("Lifecycle Status","Status do Ciclo de Vida"),
 ("Data synced","Dados sincronizados"),("Auto-refresh enabled","Atualização automática ativada"),
 ("IT Equipment","Equipamento de TI"),("Machinery","Máquinas"),("Furniture","Móveis"),
 ("Asset","Ativo"),("Location","Local"),
 ("here is your project overview for Q4","aqui está o resumo dos seus projetos do T4"),
 ("Board View","Visão do Quadro"),("Filter","Filtrar"),("Review","Revisão"),
 ("Landing Page Redesign","Redesign da Página Inicial"),("User Interviews Analysis","Análise de Entrevistas com Usuários"),
 ("Sprint Planning Prep","Preparação do Planejamento da Sprint"),("API Integration","Integração de API"),
 ("Database Schema Update","Atualização do Esquema do Banco de Dados"),
 ("Testing Payment Flow","Teste do Fluxo de Pagamento"),("Mobile App Mockups Review","Revisão das Telas do Aplicativo"),
 ("Onboarding Flow","Fluxo de Boas-Vindas"),("checks done","verificações feitas"),
 ("complete","concluído"),("Requires approval","Requer aprovação"),
 ("Gantt Chart","Gráfico de Gantt"),("Project Timeline","Linha do Tempo do Projeto"),
 ("Month","Mês"),("Today","Hoje"),("Landing Page","Página Inicial"),("API Development","Desenvolvimento da API"),
 ("Testing & QA","Testes e Qualidade"),("Deployment","Implantação"),
 ("Project / Task","Projeto / Tarefa"),("Project","Projeto"),
 ("Dashboard Overview","Visão Geral do Painel"),("Total Clients","Total de Clientes"),
 ("Active Leads","Leads Ativos"),("Open Contracts","Contratos Abertos"),
 ("CRM Pipeline","Funil de CRM"),("Drag and track deals through your pipeline","Arraste e acompanhe os negócios no funil"),
 ("deals","negócios"),("New Leads","Novos Leads"),("Contacted","Contatados"),("Qualified","Qualificados"),
 ("Proposal","Proposta"),("Won","Ganhos"),("Contact","Contato"),("days ago","dias atrás"),
 ("day ago","dia atrás"),("Healthcare","Saúde"),("Finance ·","Finanças ·"),("E-commerce","Comércio Eletrônico"),
 ("Software","Software"),("Logistics","Logística"),("Manufacturing","Indústria"),("Retail","Varejo"),
 ("Sent proposal","Proposta enviada"),("Follow-up scheduled","Retorno agendado"),("Closed","Fechado"),
 ("Won on Oct 6","Ganho em 6 de out."),(">Client<",">Cliente<"),('"Client"','"Cliente"'),("Add Client","Adicionar Cliente"),("Sector","Setor"),("Stage","Etapa"),
 ("Manage your content, media, and users in one place","Gerencie seu conteúdo, mídia e usuários em um só lugar"),
 ("Total Posts","Total de Publicações"),("Views","Visualizações"),("Active Users","Usuários Ativos"),
 ("Editor Preview","Pré-visualização do Editor"),("Draft · Editing","Rascunho · Editando"),
 (">Title<",">Título<"),("Summer Launch Campaign","Campanha de Lançamento de Verão"),
 ("Welcome to our summer launch! We are excited to announce new features rolling out this season. This update includes enhanced analytics, improved media management, and optimized performance across all devices. Preview is showing how the article will appear to readers.",
  "Bem-vindo ao nosso lançamento de verão! Estamos animados para anunciar novos recursos nesta temporada. Esta atualização inclui análises aprimoradas, gestão de mídia melhorada e desempenho otimizado em todos os dispositivos. A pré-visualização mostra como o artigo aparecerá para os leitores."),
 ("Cover Image","Imagem de Capa"),("Save Changes","Salvar Alterações"),("Preview Live","Pré-visualizar ao Vivo"),
 ("Quick Activity","Atividade Rápida"),("New post published","Nova publicação publicada"),
 ("by Spencer","por Spencer"),("minutes ago","minutos atrás"),("minute ago","minuto atrás"),
 ("Comment pending moderation","Comentário aguardando moderação"),
 ("Great insights! Looking forward to this…","Ótimas ideias! Ansioso por isso…"),
 ("Media uploaded","Mídia enviada"),("User registered","Usuário cadastrado"),("hour ago","hora atrás"),
 ("System Status","Status do Sistema"),("Server: Healthy","Servidor: Saudável"),("Storage:","Armazenamento:"),
 ("Version 2.4.1","Versão 2.4.1"),("Post","Publicação"),("Author","Autor"),("Published","Publicado"),
 ("Draft","Rascunho"),("Editing","Editando"),
 ("Overview of your inventory and operations","Visão geral do seu estoque e operações"),
 ("Updated 2 min ago","Atualizado há 2 min"),("Pending Orders","Pedidos Pendentes"),
 ("Total Value","Valor Total"),("from last month","vs. mês passado"),("from yesterday","desde ontem"),
 ("Stock Levels Over Time","Níveis de Estoque ao Longo do Tempo"),("Inventory Alerts","Alertas de Estoque"),
 ("Alertas do estoque","Alertas do estoque"),("Low stock","Estoque baixo"),("Only 8 units remaining","Restam apenas 8 unidades"),
 ("Restock","Repor"),("New supplier added","Novo fornecedor adicionado"),("Pending verification","Verificação pendente"),
 ("Restock completed","Reposição concluída"),("units added","unidades adicionadas"),
 ("Qty","Qtd."),("Enterprise","Empresarial"),
 ("Sep 24, 2024","24 de set. de 2024"),("Sep 23, 2024","23 de set. de 2024"),
 ("Oct 08, 2024","8 de out. de 2024"),("Oct 07, 2024","7 de out. de 2024"),("Oct 06, 2024","6 de out. de 2024"),
 ("Mar 12, 2024","12 de mar. de 2024"),("Jan 08, 2023","8 de jan. de 2023"),
 ("Jul 24, 2023","24 de jul. de 2023"),("May 05, 2024","5 de mai. de 2024"),
 ("Oct 14","14 de out."),("Oct 18","18 de out."),("Oct 25","25 de out."),("Oct 12","12 de out."),
 ("Oct 15","15 de out."),("Oct 16","16 de out."),("Oct 13","13 de out."),("Oct 10","10 de out."),
 ("Oct 9","9 de out."),("Oct 8","8 de out."),("Oct 02","2 de out."),("Oct 03","3 de out."),
 ("Oct 04","4 de out."),("Oct 05","5 de out."),("Oct 06","6 de out."),("Oct 07","7 de out."),
 ("Oct 08","8 de out."),("Oct 1","1º de out."),("Oct 29","29 de out."),("Oct 22","22 de out."),
 ("October 2024","outubro de 2024"),("October","outubro"),
 (">Sun<",">dom.<"),(">Mon<",">seg.<"),(">Tue<",">ter.<"),(">Wed<",">qua.<"),(">Thu<",">qui.<"),
 (">Fri<",">sex.<"),(">Sat<",">sáb.<"),
 ('"Mon"','"seg."'),('"Tue"','"ter."'),('"Wed"','"qua."'),('"Thu"','"qui."'),('"Fri"','"sex."'),
 ('"Sat"','"sáb."'),('"Sun"','"dom."'),
]

TRADUCOES += [("Subscription","Assinatura"),("2h atrás","há 2h")]

TRADUCOES += [("Updated today","Atualizado hoje"),("74 of 128","74 de 128"),
 ("Research","Pesquisa"),("Content","Conteúdo"),("Bugfix","Correção de Erro"),("Docs","Documentação")]


# Ciclo noturno 23/12/2026 1h — textos/traduções: resíduos em inglês e corrupções
TRADUCOES += [
 ("Welcome back, Spencer — here&#x27;s your financial overview · October 2024",
  "Bem-vindo de volta, Spencer — aqui está seu resumo financeiro · outubro de 2024"),
 ("Welcome back, Spencer — here's your financial overview",
  "Bem-vindo de volta, Spencer — aqui está seu resumo financeiro"),
 ("Welcome back, Spencer · Here&#x27;s what&#x27;s happening today",
  "Bem-vindo de volta, Spencer · Veja o que está acontecendo hoje"),
 ("Welcome back, Spencer · Here's what's happening today",
  "Bem-vindo de volta, Spencer · Veja o que está acontecendo hoje"),
 ("Welcome back, Spencer — here is your project overview for Q4",
  "Bem-vindo de volta, Spencer — aqui está o resumo dos seus projetos do T4"),
 ("Welcome back, Spencer", "Bem-vindo de volta, Spencer"),
 ("Search assets…", "Buscar ativos…"),
 ("Last updated today at 09:42 AM", "Atualizado hoje às 09:42"),
 ("Last updated hoje at 09:42 AM", "Atualizado hoje às 09:42"),
 ("completed", "concluído"), (" tasks", " tarefas"),
 ("· Export", "· Exportar"), ("Export data", "Exportar dados"),
 ("semana ago", "semana atrás"), ("1 week ago", "1 semana atrás"), (" AM", ""), (" PM", ""),
 (">Jan<", ">jan.<"), (">Feb<", ">fev.<"), (">Mar<", ">mar.<"), (">Apr<", ">abr.<"),
 (">May<", ">mai.<"), (">Jun<", ">jun.<"), (">Jul<", ">jul.<"), (">Aug<", ">ago.<"),
 (">Sep<", ">set.<"), (">Oct<", ">out.<"), (">Nov<", ">nov.<"), (">Dec<", ">dez.<"),
 ("· Admin", "· Administrador"), ("System Online", "Sistema Online"),
 ("Site North", "Unidade Norte"), ("Warehouse B", "Armazém B"),
 ("Mechanical Keyboard", "Teclado Mecânico"), ("USB-C Cable 2m", "Cabo USB-C 2m"),
 ("Monitor 4K Display", "Monitor 4K"), ("Laptop Pro 16", "Notebook Pro 16"),
 ("Python Basics", "Fundamentos de Python"),
 ("Data Science Fundamentals", "Fundamentos de Ciência de Dados"),
 ("UI/UX Design Workshop", "Oficina de Design UI/UX"),
 ("Produto Launch", "Lançamento do Produto"),
 ("Produto Update July", "Atualização do Produto de Julho"),
 ("Q3 Report.docx", "Relatório T3.docx"), ("Design Mock.png", "Mockup de Design.png"),
 ("Meeting Notas.md", "Notas da Reunião.md"), ("Fatura Oct.pdf", "Fatura Out.pdf"),
 ("Cloud", "Nuvem"),
]

# Ciclo noturno 23/12/2026 2h — resíduos achados na varredura de dados
TRADUCOES += [
 (" on 8 de out.", " em 8 de out."),
 ("A-01 to A-08", "A-01 a A-08"), ("B-01 to B-08", "B-01 a B-08"),
]

# Ciclo noturno 23/12/2026 3h — resíduo achado na varredura de menus
TRADUCOES += [("Depreciation", "Depreciação")]
