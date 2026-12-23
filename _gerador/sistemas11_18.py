# 11 Event Management Platform
SYSTEMS.append(dict(
 num=11, slug="sistema-011-event-management-platform", name="Event Management Platform", logo="calendar",
 theme="light-violet", title="Dashboard", subtitle="Welcome back, Spencer · Here's what's happening today",
 search="Search events, attendees…", addLabel="Add Event", entity="Evento",
 notif="", notifText="Sem notificações novas.",
 sideFoot="<b>Spencer</b> · Admin",
 menu=M(("Dashboard","grid"),("Events","calendar"),("Attendees","users"),("Tickets","card"),
        ("Venues","pin"),("Sponsors","users"),("Analytics","chart"),("Settings","gear")),
 kpis=[dict(icon="chart",label="Total Events",value="24",sub='<span class="up">+ 3 this month</span>'),
       dict(icon="card",label="Tickets Sold",value="1,248",sub='<span class="up">+12% vs last month</span>'),
       dict(icon="money",label="Revenue",value="$48,920",sub='<span class="up">+8.2% vs last month</span>'),
       dict(icon="users",label="Active Attendees",value="983",sub='<span class="up">+5.1% vs last month</span>')],
 middle=panel2("Ticket Sales","Last 30 days · October 2024 · Peak 356 · ● Online Sales · 756 · 60% ● Onsite Sales · 375 · 30% ● Discounted · 117 · 10%",
   line_chart([80,150,210,170,120,90,150,175,260,356],["Oct 1","Oct 8","Oct 15","Oct 22","Oct 29","","","","",""],"#6366f1"),
   "Event Calendar","October 2024", calendar_oct2024(18)),
 bottom='<section class="glass panel"><div class="panel-head"><div><h3>Upcoming Events</h3>'
   '<p class="sub">See all →</p></div></div>'
   + list_items([dict(icon="calendar",title="TechConf 2024",sub="Oct 14 · 120 attendees · Grand Hall",end="120"),
                 dict(icon="users",title="Design Meetup",sub="Oct 18 · 64 attendees · Studio 12",end="64"),
                 dict(icon="flag",title="Product Launch",sub="Oct 25 · 210 attendees · Convention Center",end="210")])
   + '</section>',
 tableTitle="Events", tableSub="Upcoming Events da foto", preview=6,
 columns=[dict(key="name",label="Event",ph="Event name"),dict(key="date",label="Date",ph="Oct 14"),
   dict(key="attendees",label="Attendees",ph="120"),dict(key="venue",label="Venue",ph="Grand Hall"),
   dict(key="status",label="Status",pill=True,options=["Scheduled","Active","Completed"])],
 records=[dict(name="TechConf 2024",_sub="Grand Hall",date="Oct 14",attendees="120 attendees",venue="Grand Hall",status="Scheduled"),
          dict(name="Design Meetup",_sub="Studio 12",date="Oct 18",attendees="64 attendees",venue="Studio 12",status="Scheduled"),
          dict(name="Product Launch",_sub="Convention Center",date="Oct 25",attendees="210 attendees",venue="Convention Center",status="Scheduled")],
 foto="Foto 11 — tema claro roxo/azul, KPIs de eventos/ingressos/receita/participantes, gráfico Ticket Sales 30 dias (pico 356), calendário de outubro/2024, Upcoming Events.",
 inferido="Números do calendário na foto estão embaralhados/repetidos; usado o calendário real de outubro/2024 com dia 18 destacado como na foto. Pontos da curva estimados.",
))

# 12 Order Management System
SYSTEMS.append(dict(
 num=12, slug="sistema-012-order-management-system", name="Order Management System", logo="layers",
 theme="dark-warehouse", title="Order Management System", subtitle="Spencer · Admin · Online",
 search="Search orders, customers…", addLabel="Add Order", entity="Pedido",
 notif="", notifText="36 envios pendentes.",
 sideFoot="<b>v2.4.1 · Pro Plan</b><br>Upgrade to Pro",
 menu=M(("Dashboard","grid"),("Orders","doc"),("Customers","users"),("Products","box"),
        ("Payments","card"),("Shipping","truck"),("Returns","refresh"),("Settings","gear")),
 kpis=[dict(icon="chart",label="Total Orders",value="1,248",sub='<span class="up">+12.5% vs last month ↑</span>'),
       dict(icon="money",label="Revenue",value="$84,392",sub='<span class="up">+8.2% vs last month ↑</span>'),
       dict(icon="truck",label="Pending Shipments",value="36",sub='<span class="down">-3 since yesterday</span>'),
       dict(icon="refresh",label="Returns",value="14",sub='<span class="down">-5.1% vs last month</span>')],
 middle='<section class="glass panel"><div class="panel-head"><div><h3>Revenue Overview</h3>'
   '<p class="sub">Last 7 Days · Average: $12,056 · Peak: $15,920 on Oct 08 · +8.2%</p></div></div>'
   + line_chart([8200,9100,12400,14200,10800,13600,15920],["Oct 02","Oct 03","Oct 04","Oct 05","Oct 06","Oct 07","Oct 08"],"#2dd4bf")
   + '</section>',
 tableTitle="Recent Orders", tableSub="Last 6 transactions · Filter · Export", preview=6,
 columns=[dict(key="name",label="Order ID",ph="#ORD-10284"),dict(key="customer",label="Customer",ph="Customer"),
   dict(key="product",label="Product",ph="Product"),
   dict(key="status",label="Status",pill=True,options=["Delivered","Processing","Shipped","Returned"]),
   dict(key="amount",label="Amount",ph="$199.00"),dict(key="date",label="Date",ph="Oct 08, 2024")],
 records=[dict(name="#ORD-10284",_sub="Emma Rodriguez",customer="Emma Rodriguez",product="Wireless Headphones",status="Delivered",amount="$199.00",date="Oct 08, 2024"),
          dict(name="#ORD-10283",_sub="Liam Chen",customer="Liam Chen",product="Smart Watch Pro",status="Processing",amount="$329.00",date="Oct 08, 2024"),
          dict(name="#ORD-10282",_sub="Noah Patel",customer="Noah Patel",product="Gaming Keyboard",status="Shipped",amount="$89.50",date="Oct 07, 2024"),
          dict(name="#ORD-10281",_sub="Olivia Kim",customer="Olivia Kim",product="USB-C Hub",status="Delivered",amount="$45.00",date="Oct 07, 2024"),
          dict(name="#ORD-10280",_sub="James Wilson",customer="James Wilson",product="MacBook Sleeve",status="Returned",amount="$29.99",date="Oct 06, 2024"),
          dict(name="#ORD-10279",_sub="Sophia Martinez",customer="Sophia Martinez",product="Phone Charger",status="Delivered",amount="$24.99",date="Oct 06, 2024")],
 foto="Foto 12 — tema escuro azul, KPIs de pedidos/receita/envios/devoluções, tabela Recent Orders com 6 pedidos, gráfico Revenue Overview 7 dias.",
 inferido="Pontos diários do gráfico estimados a partir da média e do pico transcritos.",
))

# 13 Task Management System
SYSTEMS.append(dict(
 num=13, slug="sistema-013-task-management-system", name="Task Management System", brandSub="TMS", logo="box",
 theme="dark-warehouse", title="Task Management System", subtitle="Spencer · Admin · Online",
 search="Search tasks, projects…", addLabel="New Task", entity="Tarefa",
 notif="", notifText="6 tarefas atrasadas.",
 sideFoot="<b>TMS</b><br>74 of 128 tasks completed",
 menu=M(("Dashboard","grid"),("My Tasks","doc"),("Projects","folder"),("Calendar","calendar"),
        ("Teams","users"),("Time Tracking","clock"),("Reports","report"),("Settings","gear")),
 kpis=[dict(icon="doc",label="Total Tasks",value="128",sub='<span class="up">↗12 this week</span>'),
       dict(icon="check",label="Completed",value="74",sub='<span class="up">↗ 8 today</span>'),
       dict(icon="clock",label="In Progress",value="32",sub='<span class="warn-t">↗ 3 today</span>'),
       dict(icon="alert",label="Overdue",value="6",sub='<span class="down">-2 from last week</span>')],
 middle='<section class="glass panel"><div class="panel-head"><div><h3>Kanban Board</h3>'
   '<p class="sub">To Do · In Progress · Done</p></div>'
   '<button class="btn" onclick="openModal()">+ New Task</button></div>'
   + kanban([("To Do",3,[dict(title="Design landing page UI",pill="Design",sub="3/5 subtasks",bar=60),
                          dict(title="Research competitor apps",pill="Research",pillcls="gray",sub="Due · Oct 12"),
                          dict(title="Copywriting for hero section",pill="Content",pillcls="amber",sub="Due · Oct 14")]),
             ("In Progress",3,[dict(title="Mobile app onboarding flow",pill="Design",sub="75% · Due today",bar=75),
                                dict(title="Fix auth error bug",pill="Bugfix",pillcls="red",sub="30% · Oct 15 · High priority",bar=30)]),
             ("Done",2,[dict(title="QA testing for payments",pill="Completed · Oct 9",pillcls="green",sub=""),
                         dict(title="Update documentation",pill="Docs",pillcls="gray",sub="Completed · Oct 8")])])
   + '</section>',
 bottom=panel2("Progress Overview","74 of 128 tasks completed · ● Completed 58% ● Remaining 42%",
   donut([("Completed",58,"#0ea5e9","74 tasks"),("Remaining",42,"#334155","54 tasks")],"58%","completed"),
   "Weekly Analytics","↑ 14% increase vs last week",
   vbars([("Mon",8),("Tue",12),("Wed",10),("Thu",14),("Fri",18),("Sat",11),("Sun",7)])),
 tableTitle="Tasks", tableSub="Cartões do Kanban Board da foto", preview=8,
 columns=[dict(key="name",label="Task",ph="Task name"),dict(key="tag",label="Tag",
   options=["Design","Research","Content","Bugfix","Docs"]),
   dict(key="status",label="Status",pill=True,options=["To Do","In Progress","Done","Overdue"]),
   dict(key="progress",label="Progress",bar=True,ph="75%"),dict(key="due",label="Due",ph="Oct 12")],
 records=[dict(name="Design landing page UI",_sub="3/5 subtasks",tag="Design",status="To Do",progress="60%",due="—"),
          dict(name="Research competitor apps",_sub="Research",tag="Research",status="To Do",progress="0%",due="Oct 12"),
          dict(name="Copywriting for hero section",_sub="Content",tag="Content",status="To Do",progress="0%",due="Oct 14"),
          dict(name="Mobile app onboarding flow",_sub="Design",tag="Design",status="In Progress",progress="75%",due="Due today"),
          dict(name="Fix auth error bug",_sub="High priority",tag="Bugfix",status="In Progress",progress="30%",due="Oct 15"),
          dict(name="QA testing for payments",_sub="Completed · Oct 9",tag="Docs",status="Done",progress="100%",due="Oct 9"),
          dict(name="Update documentation",_sub="Docs",tag="Docs",status="Done",progress="100%",due="Oct 8")],
 foto="Foto 13 — tema escuro azul, KPIs de tarefas, Kanban Board (To Do/In Progress/Done), Progress Overview 58%, Weekly Analytics em barras.",
 inferido="Coluna In Progress mostra contador 3 mas só 2 cartões visíveis na foto; mantidos os 2 visíveis e o contador 3.",
))

# 14 Asset Management Dashboard
asset_cards = '<div class="file-grid" style="grid-template-columns:1fr 1fr">' + "".join(
  f'<div class="file-card"><span class="pill {pc}">{esc(tag)}</span><b>{esc(n)}</b>'
  f'<small>{esc(sn)}</small><span class="pill {sc}" style="margin-top:8px">{esc(st)}</span>'
  f'<small style="margin-top:8px">{esc(meta)}</small></div>'
  for tag, pc, n, sn, st, sc, meta in [
   ("IT EQUIPMENT","blue","Laptop Pro 16","SN: LT-90428 · HQ · Floor 3","Active","green","Purchased: Mar 12, 2024 · Value: $2,100 · Condition: Good"),
   ("EQUIPMENT","amber","Machinery CX-22","SN: MC-77812 · Warehouse B","Maintenance","amber","Purchased: Jan 08, 2023 · Value: $14,500 · Condition: Service due"),
   ("VEHICLE","blue","Vehicle FL-204","SN: VH-33109 · Site North","Active","green","Purchased: Jul 24, 2023 · Value: $28,900 · Mileage: 12,430 mi"),
   ("IT EQUIPMENT","blue","Monitor 4K Display","SN: MN-55011 · HQ · Floor 2","Active","green","Purchased: May 05, 2024 · Value: $650 · Condition: Good")]) + '</div>'
SYSTEMS.append(dict(
 num=14, slug="sistema-014-asset-management-dashboard", name="Asset Management", brandSub="DASHBOARD", logo="box",
 theme="dark-purple", title="Asset Management Dashboard",
 subtitle="Monitor and manage your assets · Last updated today at 09:42 AM · All locations",
 search="Search assets…", addLabel="Add Asset", entity="Ativo",
 notif="", notifText="97 ativos em manutenção.",
 sideFoot="<b>Spencer</b> · Admin<br>spencer@company.com",
 menu=M(("Overview","grid"),("Assets","box"),("Categories","folder"),("Maintenance","wrench"),
        ("Depreciation","chart"),("Locations","pin"),("Users","users"),("Settings","gear")),
 kpis=[dict(icon="building",label="Total Assets",value="1,248",sub='<span class="up">+32 this month · ↑ 2.6%</span>'),
       dict(icon="check",label="Active Assets",value="1,062",sub='<span class="up">85.1% operational · ↑ 1.3%</span>'),
       dict(icon="wrench",label="In Maintenance",value="97",sub='<span class="warn-t">7.8% of total · ↓ 1.2%</span>'),
       dict(icon="chart",label="Depreciation (YTD)",value="$184.3k",sub='<span class="down">-$12.4k vs last quarter · ↓ 6.3%</span>')],
 middle=panel2("Asset Grid","42 assets · Filters · Sort · View all →", asset_cards,
   "Asset Lifecycle Overview","● Active ● Maintenance ● Retired",
   line_chart([300,620,700,760,940,1080,1120],["Jan","Feb","Mar","Apr","May","Jun","Jul"],"#38bdf8","#fb923c",[180,420,460,520,640,800,860])),
 bottom=panel2("Depreciation by Category","IT Equipment 42% · Machinery 28% · Vehicles 20% · Furniture 10%",
   hbars([("IT",42),("Mach.",28),("Vehic.",20),("Furn.",10)]),
   "Lifecycle Status","● Active 85% ● Maintenance 8% ● Retired 7% · Data synced · Updated 2 minutes ago · Auto-refresh enabled",
   donut([("Active",85,"#38bdf8","85%"),("Maintenance",8,"#fb923c","8%"),("Retired",7,"#a78bfa","7%")],"1,248","Total Assets")),
 tableTitle="Assets", tableSub="Asset Grid da foto", preview=6,
 columns=[dict(key="name",label="Asset",ph="Laptop Pro 16"),dict(key="cat",label="Category",
   options=["IT Equipment","Equipment","Vehicle","Furniture"]),
   dict(key="status",label="Status",pill=True,options=["Active","Maintenance","Retired"]),
   dict(key="value",label="Value",ph="$2,100"),dict(key="location",label="Location",ph="HQ · Floor 3")],
 records=[dict(name="Laptop Pro 16",_sub="SN: LT-90428",cat="IT Equipment",status="Active",value="$2,100",location="HQ · Floor 3"),
          dict(name="Machinery CX-22",_sub="SN: MC-77812",cat="Equipment",status="Maintenance",value="$14,500",location="Warehouse B"),
          dict(name="Vehicle FL-204",_sub="SN: VH-33109",cat="Vehicle",status="Active",value="$28,900",location="Site North"),
          dict(name="Monitor 4K Display",_sub="SN: MN-55011",cat="IT Equipment",status="Active",value="$650",location="HQ · Floor 2")],
 foto="Foto 14 — tema escuro, KPIs de ativos/manutenção/depreciação, Asset Grid com 4 ativos, Asset Lifecycle Overview, Depreciation by Category, Lifecycle Status.",
 inferido="Eixo do gráfico de ciclo de vida parcialmente ilegível na foto; curvas estimadas mantendo Active/Maintenance/Retired.",
))

# 15 Project Management Hub
gantt_rows = [("Landing Page",0,62,"In Progress","blue"),("API Development",0,82,"In Progress","blue"),
              ("Testing & QA",0,96,"Planned","amber"),("Deployment",0,100,"Planned","teal")]
gantt = ('<div class="roadmap"><div class="rm-head"><span></span><span>Oct 9 · Oct 10 · Oct 11 · Oct 12 · '
         'Oct 13 · Oct 14 (Today) · Oct 15 · Oct 16 · Oct 17 · Oct 18 · Oct 19</span><span></span></div>'
         + "".join(f'<div class="rm-row"><b>{n}</b><div class="rm-track"><i style="left:{a}%;width:{b-a}%"></i></div>'
                   f'<span class="pill {c}">{s}</span></div>' for n, a, b, s, c in gantt_rows) + '</div>')
SYSTEMS.append(dict(
 num=15, slug="sistema-015-project-management-hub", name="Central de Gestão de Projetos", logo="layers",
 theme="light", title="Project Management Hub",
 subtitle="Welcome back, Spencer — here is your project overview for Q4",
 search="Search projects, tasks…", addLabel="New Project", entity="Projeto",
 notif="3", notifText="3 notificações do projeto.",
 sideFoot="<b>Spencer</b> · Admin · Online",
 menu=M(("Overview","grid"),("Projects","folder"),("Tasks","doc"),("Timeline","clock"),
        ("Team","users"),("Files","doc"),("Budget","wallet"),("Settings","gear")),
 kpis=[dict(icon="doc",label="To Do",value="3",sub="Kanban Board"),
       dict(icon="refresh",label="In Progress",value="2",sub="Kanban Board"),
       dict(icon="search",label="Review",value="2",sub="Kanban Board"),
       dict(icon="check",label="Done",value="4",sub="Kanban Board")],
 middle='<section class="glass panel"><div class="panel-head"><div><h3>Kanban Board</h3>'
   '<p class="sub">Filter · Board View</p></div>'
   '<button class="btn" onclick="openModal()">+ New Project</button></div>'
   + kanban([("To Do",3,[dict(title="Landing Page Redesign",pill="DESIGN",sub="Oct 12"),
                          dict(title="User Interviews Analysis",pill="RESEARCH",pillcls="gray",sub="2/4 completed · 50%",bar=50),
                          dict(title="Sprint Planning Prep",pill="PLANNING",pillcls="amber",sub="Due Oct 15 · High priority")]),
             ("In Progress",2,[dict(title="API Integration",pill="DEV",sub="60% complete · Oct 14",bar=60),
                                dict(title="Database Schema Update",pill="DEV",sub="3/5 tasks · Oct 16",bar=60)]),
             ("Review",2,[dict(title="Testing Payment Flow",pill="QA",pillcls="amber",sub="4/5 checks done"),
                           dict(title="Mobile App Mockups Review",pill="DESIGN",sub="Requires approval · Oct 13")]),
             ("Done",4,[dict(title="Onboarding Flow",pill="DONE",pillcls="green",sub="4/5 checks done"),
                         dict(title="Onboarding Flow",pill="DONE",pillcls="green",sub="Completed · Oct 10 · Completed · Oct 9")])])
   + '</section>',
 bottom=f'<section class="glass panel"><div class="panel-head"><div><h3>Gantt Chart</h3>'
   f'<p class="sub">Project Timeline · October 2024 · Month · Zoom</p></div></div>{gantt}</section>',
 tableTitle="Projects", tableSub="Cartões do Kanban Board da foto", preview=8,
 columns=[dict(key="name",label="Project / Task",ph="Landing Page Redesign"),dict(key="tag",label="Tag",
   options=["DESIGN","RESEARCH","PLANNING","DEV","QA"]),
   dict(key="status",label="Status",pill=True,options=["To Do","In Progress","Review","Done"]),
   dict(key="progress",label="Progress",bar=True,ph="60%"),dict(key="due",label="Due",ph="Oct 12")],
 records=[dict(name="Landing Page Redesign",_sub="DESIGN",tag="DESIGN",status="To Do",progress="0%",due="Oct 12"),
          dict(name="User Interviews Analysis",_sub="2/4 completed",tag="RESEARCH",status="To Do",progress="50%",due="—"),
          dict(name="Sprint Planning Prep",_sub="High priority",tag="PLANNING",status="To Do",progress="0%",due="Oct 15"),
          dict(name="API Integration",_sub="60% complete",tag="DEV",status="In Progress",progress="60%",due="Oct 14"),
          dict(name="Database Schema Update",_sub="3/5 tasks",tag="DEV",status="In Progress",progress="60%",due="Oct 16"),
          dict(name="Testing Payment Flow",_sub="4/5 checks done",tag="QA",status="Review",progress="80%",due="—"),
          dict(name="Mobile App Mockups Review",_sub="Requires approval",tag="DESIGN",status="Review",progress="0%",due="Oct 13"),
          dict(name="Onboarding Flow",_sub="Completed · Oct 10",tag="DESIGN",status="Done",progress="100%",due="Oct 10")],
 foto="Foto 15 — tema claro, Kanban Board com 4 colunas (To Do/In Progress/Review/Done), Gantt Chart de outubro/2024 com 4 frentes.",
 inferido="Foto não traz KPIs; os 4 cartões do topo usam os contadores das colunas do Kanban. Coluna Done mostra contador 4 com 2 cartões visíveis (Onboarding Flow repetido na foto, mantido).",
))

# 16 Client Management Suite
SYSTEMS.append(dict(
 num=16, slug="sistema-016-client-management-suite", name="Client Management Suite", logo="box",
 theme="light", title="Dashboard Overview", subtitle="Client Management Suite · Spencer · Admin",
 search="Search clients, leads…", addLabel="Add Client", entity="Cliente",
 notif="", notifText="3 contratos vencendo em breve.",
 sideFoot="<b>v2.4.1</b>",
 menu=M(("Dashboard","grid"),("Clients","users"),("Leads","target"),("Invoices","doc"),
        ("Contracts","doc"),("Support","chat"),("Analytics","chart"),("Settings","gear")),
 kpis=[dict(icon="users",label="Total Clients",value="128",sub='<span class="up">↗ +12 this month</span>'),
       dict(icon="target",label="Active Leads",value="42",sub='<span class="up">+5 this week</span>'),
       dict(icon="money",label="Revenue",value="$84.2k",sub='<span class="up">+8.2% vs last month</span>'),
       dict(icon="doc",label="Open Contracts",value="18",sub='<span class="warn-t">3 expiring soon</span>')],
 middle='<section class="glass panel"><div class="panel-head"><div><h3>CRM Pipeline</h3>'
   '<p class="sub">Drag and track deals through your pipeline · Updated today · 11 deals</p></div></div>'
   + kanban([("New Leads",3,[dict(title="Nova Tech",sub="Tech · $12k · Contact: Jamie Lee · 2 days ago"),
                              dict(title="Orion Labs",sub="Healthcare · $8.5k · Contact: Alex Chen · 3 days ago")]),
             ("Contacted",4,[dict(title="Summit Co",sub="Finance · $22k · Contact: Taylor · Today"),
                              dict(title="Bluewave",sub="E-commerce · $15k · Contact: Morgan · Yesterday")]),
             ("Contacted",2,[dict(title="BixelWorks",sub="Software · $22k · Contact: Jordan · 2 days ago"),
                              dict(title="Apex Solutions",sub="Logistics · $9k · Contact: Casey · 1 day ago")]),
             ("Qualified",2,[dict(title="Zenith Corp",sub="SaaS · $30k · Contact: Jordan · 2 days ago"),
                              dict(title="Cloudify",sub="Cloud · $18k · Contact: Robin · 4 days ago")]),
             ("Proposal",2,[dict(title="Vertex Inc",sub="Manufacturing · $45k · Contact: Sam · Sent proposal"),
                             dict(title="Horizon LLC",sub="Retail · $25k · Contact: Avery · Follow-up scheduled")]),
             ("Won",1,[dict(title="Brightpath",sub="Marketing · $20k · Closed · $20k · Won on Oct 6")])])
   + '</section>',
 tableTitle="Clients", tableSub="Negócios do CRM Pipeline da foto", preview=8,
 columns=[dict(key="name",label="Client",ph="Nova Tech"),dict(key="sector",label="Sector",ph="Tech"),
   dict(key="stage",label="Stage",pill=True,options=["New Leads","Contacted","Qualified","Proposal","Won"]),
   dict(key="value",label="Value",ph="$12k"),dict(key="contact",label="Contact",ph="Jamie Lee")],
 records=[dict(name="Nova Tech",_sub="Tech",sector="Tech",stage="New Leads",value="$12k",contact="Jamie Lee"),
          dict(name="Orion Labs",_sub="Healthcare",sector="Healthcare",stage="New Leads",value="$8.5k",contact="Alex Chen"),
          dict(name="Summit Co",_sub="Finance",sector="Finance",stage="Contacted",value="$22k",contact="Taylor"),
          dict(name="Bluewave",_sub="E-commerce",sector="E-commerce",stage="Contacted",value="$15k",contact="Morgan"),
          dict(name="Zenith Corp",_sub="SaaS",sector="SaaS",stage="Qualified",value="$30k",contact="Jordan"),
          dict(name="Cloudify",_sub="Cloud",sector="Cloud",stage="Qualified",value="$18k",contact="Robin"),
          dict(name="Vertex Inc",_sub="Manufacturing",sector="Manufacturing",stage="Proposal",value="$45k",contact="Sam"),
          dict(name="Brightpath",_sub="Marketing",sector="Marketing",stage="Won",value="$20k",contact="—")],
 foto="Foto 16 — tema claro azul, KPIs de clientes/leads/receita/contratos, CRM Pipeline com 6 colunas e 11 negócios.",
 inferido="Foto traz duas colunas 'Contacted' (provável artefato da imagem) e um nome ilegível ('BixelWforke'); mantidas as duas colunas e o nome lido como BixelWorks, sinalizado aqui.",
))

# 17 Content Management System
editor = ('<div class="editor"><label class="pill gray">Title</label>'
  '<input id="cmsTitle" aria-label="Título do artigo" value="Summer Launch Campaign" style="margin-top:8px">'
  '<div class="toolbar"><button onclick="toast(\'Negrito aplicado no editor.\')"><b>B</b></button>'
  '<button onclick="toast(\'Itálico aplicado no editor.\')"><i>I</i></button>'
  '<button onclick="toast(\'Sublinhado aplicado no editor.\')"><u>U</u></button>'
  '<button onclick="toast(\'Link inserido no editor.\')">🔗</button></div>'
  '<textarea id="cmsBody" aria-label="Corpo do artigo">Welcome to our summer launch! We are excited to announce new features rolling '
  'out this season. This update includes enhanced analytics, improved media management, and optimized '
  'performance across all devices. Preview is showing how the article will appear to readers.</textarea>'
  '<p class="sub" style="margin-top:11px">🖼 Cover Image: summer-launch.jpg — 1200×600</p>'
  '<div style="display:flex;gap:10px;flex-wrap:wrap">'
  '<button class="btn" onclick="toast(\'Alterações salvas: \' + document.getElementById(\'cmsTitle\').value)">Save Changes</button>'
  '<button class="btn ghost" onclick="toast(\'Pré-visualização ao vivo do artigo.\')">Preview Live</button></div></div>')
SYSTEMS.append(dict(
 num=17, slug="sistema-017-content-management-system", name="Content Management System", brandSub="CMS · CONTENT MANAGEMENT",
 logo="layers", theme="light", title="Content Management System",
 subtitle="Manage your content, media, and users in one place",
 search="Search content…", addLabel="New Post", entity="Publicação",
 notif="", notifText="Comentário aguardando moderação.",
 sideFoot="<b>Spencer</b> · Admin · Online<br>Version 2.4.1",
 menu=M(("Dashboard","grid"),("Posts","doc"),("Media","layers"),("Pages","doc"),
        ("Users","users"),("Comments","chat"),("Analytics","chart"),("Settings","gear")),
 kpis=[dict(icon="chart",label="Total Posts",value="1,248",sub='<span class="up">↗ +12% this month</span><br>vs last month'),
       dict(icon="search",label="Views",value="34.2k",sub='<span class="up">↗ +8.4% this month</span><br>vs last month'),
       dict(icon="chat",label="Comments",value="892",sub='<span class="up">↑ +5.2% this month</span><br>vs last month'),
       dict(icon="users",label="Active Users",value="412",sub='<span class="up">↑ +3.1% this month</span><br>vs last month')],
 middle=panel2("Editor Preview","Draft · Editing", editor,
   "Quick Activity","System Status · ● Server: Healthy · ● Storage: 68% used",
   list_items([dict(icon="check",title="New post published",sub="“Product Update July” by Spencer · 2 minutes ago",end="●",endcolor="#16a34a"),
               dict(icon="alert",title="Comment pending moderation",sub="“Great insights! Looking forward to this…” · 15 minutes ago",end="●",endcolor="#d97706"),
               dict(icon="layers",title="Media uploaded",sub="summer-banner.png · 32 minutes ago",end="●",endcolor="#2563eb"),
               dict(icon="users",title="User registered",sub="jane.doe@example.com · 1 hour ago",end="●",endcolor="#7c3aed")])),
 tableTitle="Posts", tableSub="Publicações citadas na foto", preview=6,
 columns=[dict(key="name",label="Post",ph="Post title"),dict(key="author",label="Author",ph="Spencer"),
   dict(key="status",label="Status",pill=True,options=["Published","Draft","Pending Review"]),
   dict(key="views",label="Views",ph="34.2k"),dict(key="when",label="When",ph="2 minutes ago")],
 records=[dict(name="Summer Launch Campaign",_sub="Draft · Editing",author="Spencer",status="Draft",views="—",when="Editing"),
          dict(name="Product Update July",_sub="New post published",author="Spencer",status="Published",views="—",when="2 minutes ago")],
 foto="Foto 17 — tema claro, KPIs de publicações/visualizações/comentários/usuários, Editor Preview com rascunho, Quick Activity e System Status.",
 inferido="Editor funcional local (título/corpo editáveis, salvar gera confirmação); sem servidor de publicação.",
))

# 18 Inventory Management Pro
SYSTEMS.append(dict(
 num=18, slug="sistema-018-inventory-management-pro", name="Inventory Management Pro", brandSub="v2.4 · Enterprise",
 logo="box", theme="dark-teal", title="Dashboard",
 subtitle="Overview of your inventory and operations · Updated 2 min ago",
 search="Search products, orders, suppliers…", addLabel="New Order", entity="Pedido",
 notif="3", notifText="3 alertas de estoque.",
 sideFoot="<b>Spencer</b> · Admin<br>spencer@company.com",
 menu=M(("Dashboard","grid"),("Products","box"),("Stock","report"),("Orders","doc"),
        ("Suppliers","truck"),("Warehouses","building"),("Analytics","chart"),("Settings","gear")),
 kpis=[dict(icon="box",label="Total Products",value="1,248",sub='<span class="up">+12% from last month ↑</span>'),
       dict(icon="alert",label="Low Stock",value="23",sub='<span class="down">-4 from yesterday ↓</span>'),
       dict(icon="doc",label="Pending Orders",value="56",sub='<span class="up">+8 today ↑</span>'),
       dict(icon="money",label="Total Value",value="$124,580",sub='<span class="up">+6.2% this month ↑</span>')],
 middle=panel2("Stock Levels Over Time","Last 6 Months · ● In Stock ● Low Stock",
   line_chart([420,560,640,900,720,820,1020,760],["Apr","May","Jun","Jul","Aug","Sep","Oct","Nov"],"#38bdf8","#fbbf24",[120,150,140,210,180,200,240,190]),
   "Inventory Alerts","Alertas do estoque",
   list_items([dict(icon="alert",title="Low stock: USB-C Cable 2m",sub="Only 8 units remaining · Restock",end="⚠",endcolor="#d97706"),
               dict(icon="users",title="New supplier added: TechParts Co.",sub="Pending verification · Review",end="●",endcolor="#2563eb"),
               dict(icon="check",title="Restock completed: Mechanical Keyboard",sub="50 units added · Today, 09:12 AM",end="✓",endcolor="#16a34a")])),
 tableTitle="Recent Orders", tableSub="+ New Order", preview=6,
 columns=[dict(key="name",label="Order ID",ph="#ORD-9821"),dict(key="product",label="Product",ph="Product"),
   dict(key="qty",label="Qty",ph="24"),
   dict(key="status",label="Status",pill=True,options=["Delivered","Processing","Shipped","Pending"]),
   dict(key="date",label="Date",ph="Sep 24, 2024")],
 records=[dict(name="#ORD-9821",_sub="Wireless Headphones",product="Wireless Headphones",qty="24",status="Delivered",date="Sep 24, 2024"),
          dict(name="#ORD-9820",_sub="USB-C Cable 2m",product="USB-C Cable 2m",qty="100",status="Processing",date="Sep 24, 2024"),
          dict(name="#ORD-9819",_sub="Mechanical Keyboard",product="Mechanical Keyboard",qty="12",status="Shipped",date="Sep 23, 2024"),
          dict(name="#ORD-9818",_sub="Monitor 27\" 4K",product="Monitor 27\" 4K",qty="5",status="Pending",date="Sep 23, 2024")],
 foto="Foto 18 — tema escuro teal/azul, KPIs de produtos/estoque baixo/pedidos/valor, Stock Levels Over Time, Recent Orders, Inventory Alerts.",
 inferido="Pontos do gráfico de estoque estimados pela curva (eixo ilegível na foto).",
))
