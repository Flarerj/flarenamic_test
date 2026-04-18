# ── DADOS DA FLARENAMIC ──────────────────────────────────────
# Futuramente estes dados vêm da base de dados (Supabase/PostgreSQL)

STATS = [
    {"n": "01", "label": "PROJETOS ATIVOS",  "value": "12",   "unit": "projetos"},
    {"n": "02", "label": "CLIENTES",          "value": "38",   "unit": "empresas"},
    {"n": "03", "label": "FATURAÇÃO MENSAL",  "value": "84.2", "unit": "k€"},
    {"n": "04", "label": "EQUIPA",            "value": "9",    "unit": "pessoas"},
]

PROJETOS = [
    {"id": 1, "name": "Linha Automação — Siemens",    "type": "AUTOMAÇÃO",   "status": "EM CURSO",  "prog": 72,  "cliente": "Siemens Portugal",  "valor": "120.000€"},
    {"id": 2, "name": "BIM Industrial — Porto Norte", "type": "BIM",         "status": "EM CURSO",  "prog": 45,  "cliente": "Porto Norte SA",     "valor": "45.000€"},
    {"id": 3, "name": "Braço Robótico — Bosch Braga", "type": "ROBÓTICA",    "status": "PROPOSTA",  "prog": 10,  "cliente": "Bosch Portugal",     "valor": "85.000€"},
    {"id": 4, "name": "Instalações Elétricas — Sul",  "type": "INSTALAÇÕES", "status": "CONCLUÍDO", "prog": 100, "cliente": "Grupo Sul",          "valor": "32.000€"},
    {"id": 5, "name": "SCADA Retrofit — Renault",     "type": "AUTOMAÇÃO",   "status": "EM CURSO",  "prog": 58,  "cliente": "Renault CACIA",      "valor": "67.000€"},
]

CLIENTES = [
    {"id": 1, "empresa": "Bosch Portugal",    "contacto": "João Silva",    "email": "j.silva@bosch.pt",    "telefone": "+351 253 000 000", "setor": "Automóvel",     "valor_total": "210.000€"},
    {"id": 2, "empresa": "Renault CACIA",     "contacto": "Ana Costa",     "email": "a.costa@renault.pt",  "telefone": "+351 234 000 000", "setor": "Automóvel",     "valor_total": "187.000€"},
    {"id": 3, "empresa": "Siemens Portugal",  "contacto": "Pedro Martins", "email": "p.martins@siemens.pt","telefone": "+351 210 000 000", "setor": "Indústria",     "valor_total": "320.000€"},
    {"id": 4, "empresa": "Continental Braga", "contacto": "Maria Santos",  "email": "m.santos@conti.pt",   "telefone": "+351 253 100 000", "setor": "Automóvel",     "valor_total": "95.000€"},
    {"id": 5, "empresa": "Yazaki Ovar",       "contacto": "Carlos Ferreira","email": "c.ferreira@yazaki.pt","telefone": "+351 256 000 000", "setor": "Eletrónica",   "valor_total": "67.000€"},
]

OPORTUNIDADES = [
    {"id": 1, "company": "Bosch Portugal",    "area": "Robótica Colaborativa", "value": "85k€",  "prob": 82, "stage": "PROPOSTA",   "hot": True},
    {"id": 2, "company": "Renault CACIA",     "area": "Automação Linha",        "value": "120k€", "prob": 65, "stage": "NEGOCIAÇÃO", "hot": True},
    {"id": 3, "company": "Continental Braga", "area": "BIM & Instalações",      "value": "42k€",  "prob": 45, "stage": "CONTACTO",   "hot": False},
    {"id": 4, "company": "Yazaki Ovar",       "area": "SCADA Retrofit",         "value": "67k€",  "prob": 71, "stage": "PROPOSTA",   "hot": False},
    {"id": 5, "company": "Grupo Portucel",    "area": "Automação Processo",     "value": "210k€", "prob": 30, "stage": "PROSPEÇÃO",  "hot": False},
]

EVENTOS = [
    {"id": 1, "nome": "Executive Programme AI & Digital",    "instituicao": "Porto Business School", "data": "Mar 2025", "local": "Porto, Portugal",       "tipo": "Formação",    "relevancia": "Ideal para gestores de automação entenderem o impacto da IA industrial.", "link": "https://pbs.up.pt"},
    {"id": 2, "nome": "INSEAD — Operations & Technology",    "instituicao": "INSEAD",                "data": "Abr 2025", "local": "Fontainebleau, França", "tipo": "Formação",    "relevancia": "Liderança em operações industriais e cadeias de valor globais.",          "link": "https://executive.insead.edu"},
    {"id": 3, "nome": "Hannover Messe 2025",                 "instituicao": "Deutsche Messe AG",     "data": "Mai 2025", "local": "Hannover, Alemanha",    "tipo": "Feira",       "relevancia": "Principal feira mundial de automação industrial e robótica.",             "link": "https://www.hannovermesse.de"},
    {"id": 4, "nome": "SPS Smart Production Solutions",      "instituicao": "SPS Automation",        "data": "Nov 2025", "local": "Nuremberga, Alemanha",  "tipo": "Feira",       "relevancia": "Foco em PLCs, cobots e soluções de controlo industrial.",                "link": "https://www.sps-messe.de"},
    {"id": 5, "nome": "COTEC Innovation Summit",             "instituicao": "COTEC Portugal",        "data": "Jun 2025", "local": "Lisboa, Portugal",      "tipo": "Conferência", "relevancia": "Networking com grandes industriais e oportunidades de I&D nacionais.",   "link": "https://www.cotec.pt"},
    {"id": 6, "nome": "MIT Sloan — Manufacturing & Ops",     "instituicao": "MIT Sloan",             "data": "Set 2025", "local": "Cambridge, EUA",        "tipo": "Formação",    "relevancia": "Metodologias avançadas de manufatura e Industry 4.0.",                   "link": "https://sloan.mit.edu"},
    {"id": 7, "nome": "Forum Indústria 4.0 Portugal",        "instituicao": "APESI",                 "data": "Out 2025", "local": "Porto, Portugal",       "tipo": "Conferência", "relevancia": "Ecossistema nacional de automação, cobots e digitalização fabril.",       "link": "https://www.apesi.pt"},
    {"id": 8, "nome": "Robotics & Automation Webinar",       "instituicao": "APESI",                 "data": "Mensal",   "local": "Online",                "tipo": "Webinar",     "relevancia": "Tendências nacionais em robótica e casos de uso em PME portuguesas.",    "link": "https://www.apesi.pt"},
]

STOCK = [
    {"id": 1, "nome": "PLC Siemens S7-1200",   "ref": "6ES7214-1AG40", "categoria": "PLC",          "qtd": 4,  "qtdMin": 2,  "fornecedor": "Siemens PT",      "estado": "OK",      "preco": 420},
    {"id": 2, "nome": "Sensor Indutivo M18",   "ref": "IFM-SI5010",    "categoria": "Sensores",     "qtd": 12, "qtdMin": 10, "fornecedor": "IFM Portugal",    "estado": "OK",      "preco": 38},
    {"id": 3, "nome": "Variador Freq. 4kW",    "ref": "6SL3210-5BB21", "categoria": "Acionamentos", "qtd": 2,  "qtdMin": 3,  "fornecedor": "Siemens PT",      "estado": "BAIXO",   "preco": 680},
    {"id": 4, "nome": "Cabo Encoder 5m",       "ref": "CAB-ENC-5M",    "categoria": "Cabos",        "qtd": 0,  "qtdMin": 5,  "fornecedor": "Lapp Portugal",   "estado": "CRÍTICO", "preco": 24},
    {"id": 5, "nome": "Servomotor 400W Omron", "ref": "R88M-1M40030",  "categoria": "Acionamentos", "qtd": 3,  "qtdMin": 2,  "fornecedor": "Omron Iberia",    "estado": "OK",      "preco": 890},
    {"id": 6, "nome": "Relé Segurança Pilz",   "ref": "PNOZ-X3",       "categoria": "Segurança",    "qtd": 6,  "qtdMin": 4,  "fornecedor": "Pilz Portugal",   "estado": "OK",      "preco": 185},
    {"id": 7, "nome": "HMI Siemens KTP700",    "ref": "6AV2123-2GB03", "categoria": "Interface",    "qtd": 1,  "qtdMin": 2,  "fornecedor": "Siemens PT",      "estado": "BAIXO",   "preco": 1240},
    {"id": 8, "nome": "Cabo M12 4-pin 2m",     "ref": "CAB-M12-4P-2M", "categoria": "Cabos",        "qtd": 8,  "qtdMin": 10, "fornecedor": "Phoenix Contact", "estado": "BAIXO",   "preco": 12},
]
