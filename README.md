# Projeto Acadêmico Big Data

Repositório acadêmico com um projeto **Django + Django REST Framework (DRF)** e rotinas de **PySpark** para ingestão/transformação de dados. Agora inclui uma API REST para gerenciamento de empresas e comandos de management para importar dados a partir de ZIP/JSON e processá-los com Spark.

## 📁 Estrutura do Projeto
```
ProjetoBigData/
├── manage.py
├── db.sqlite3                # Opcional (ex.: se usar SQLite)
├── requirements.txt
├── .gitignore
├── bigData/                  # App Django + script PySpark
│   ├── models.py
│   ├── views.py
│   ├── task.py               # Script de exemplo usando Spark
│   ├── tests.py
│   ├── serializers.py        # Serializador DRF para Empresa
│   ├── api_urls.py           # Rotas DRF (DefaultRouter)
│   ├── urls.py               # Rotas do app (páginas + subrotas API)
│   └── migrations/
│   └── management/
│       └── commands/
│           ├── import_empresas_zip.py  # Importa empresas de .zip com .json
│           └── import_spark.py         # Pipeline Spark → PostgreSQL
└── mysite/                   # Configurações do projeto Django
    ├── settings.py
    ├── urls.py
    ├── wsgi.py
    └── asgi.py
```

## 🚀 Objetivo
Demonstrar:
- Uma API REST simples com DRF para a entidade Empresa (listar, criar, buscar aleatória, etc.).
- Rotina PySpark para ingestão de NDJSON (opcionalmente em .zip) e escrita em PostgreSQL.

## 🧩 Dependências Principais
- Python 3.11+ (recomendado)
- Django (>=5.2,<5.3)
- Django REST Framework
- PySpark (>=3.5,<3.6)
- PostgreSQL (para pipeline Spark e, por padrão atual, também para o Django)

Veja todas em `requirements.txt`.

## 🛠️ Pré-Requisitos
1. Instalar Python: https://www.python.org/downloads/
2. Instalar Java/OpenJDK (para PySpark). Java 8+ recomendado.
3. Instalar PostgreSQL (se for usar o padrão atual ou o pipeline Spark).
4. Git instalado.

## ⚙️ Configuração do Ambiente (Windows / PowerShell)
Dentro da pasta do projeto:
```powershell
# 1. Criar e ativar ambiente virtual
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2. Atualizar pip (opcional mas recomendado)
pip install --upgrade pip

# 3. Instalar dependências
pip install -r requirements.txt
```

## �️ Banco de Dados
Atualmente o `settings.py` está configurado para usar **PostgreSQL**:

Crie um banco e configure ele no settings.py
 
Garanta que o PostgreSQL está rodando e que o banco/usuário existem. Exemplo (com psql instalado):

```powershell
# abra o psql como superusuário local, ajuste conforme seu setup
psql -U postgres -h 127.0.0.1 -c "CREATE DATABASE opencnpj;"; psql -U postgres -h 127.0.0.1 -d opencnpj -c "\dt"
```

Caso prefira usar SQLite para desenvolvimento local rápido, edite `mysite/settings.py` e:
- Descomente o bloco de `DATABASES` para SQLite.
- Comente o bloco de PostgreSQL.

Após configurar o banco, crie as tabelas:

```powershell
python manage.py migrate
```

## ▶️ Executar o Servidor Django
```powershell
python manage.py runserver
```
Acesse: http://127.0.0.1:8000/

## 🌐 Endpoints da API (DRF)

As rotas principais estão sob `/api/` (veja `mysite/urls.py` e `bigData/api_urls.py`). Também há um espelho sob `/bigData/api/`.

- GET    `/api/empresas/`          — Lista empresas (paginação padrão 50 por página)
- POST   `/api/empresas/`          — Cria empresa `{ "nome": str, "cnpj": str }`
- GET    `/api/empresas/{id}/`     — Detalhe de uma empresa
- PUT    `/api/empresas/{id}/`     — Atualiza todos os campos
- PATCH  `/api/empresas/{id}/`     — Atualiza parcialmente
- DELETE `/api/empresas/{id}/`     — Remove
- GET    `/api/empresas/random/`   — Retorna uma empresa aleatória

Observações:
- O serializer atual (`bigData/serializers.py`) expõe os campos `nome` e `cnpj` na resposta. O `id` não é retornado no payload por padrão. Para consultar por ID, você pode obtê-lo via admin do Django ou ajustar o serializer para incluir o campo `id` (ver Melhoria sugerida abaixo).
- DRF Browsable API ativa: navegue em http://127.0.0.1:8000/api/ no navegador para testar.

## 🔎 Como testar os endpoints (Windows / PowerShell)

Você pode testar usando o navegador (Browsable API), `curl.exe` (especifique `.exe` no Windows) ou `Invoke-RestMethod` do PowerShell.

1) Listar empresas

```powershell
# curl (Windows)
curl.exe http://127.0.0.1:8000/api/empresas/

# PowerShell nativo
Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/empresas/" -Method GET | ConvertTo-Json -Depth 5
```

2) Criar empresa

```powershell
# curl (Windows)
curl.exe -X POST "http://127.0.0.1:8000/api/empresas/" -H "Content-Type: application/json" -d '{"nome":"Empresa X","cnpj":"12.345.678/0001-99"}'

# PowerShell nativo
$body = @{ nome = "Empresa X"; cnpj = "12.345.678/0001-99" } | ConvertTo-Json
Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/empresas/" -Method POST -ContentType "application/json" -Body $body | ConvertTo-Json -Depth 5
```

3) Buscar uma empresa aleatória

```powershell
curl.exe http://127.0.0.1:8000/api/empresas/random/
```

4) Detalhar/atualizar/remover por ID

Como o payload atual não retorna `id`, recupere o ID via admin do Django em http://127.0.0.1:8000/admin/ (registre o modelo no admin se necessário) ou ajuste o serializer para incluir `id`.

Exemplo de atualização total (PUT) supondo ID 1:

```powershell
curl.exe -X PUT "http://127.0.0.1:8000/api/empresas/1/" -H "Content-Type: application/json" -d '{"nome":"Empresa XZ","cnpj":"12.345.678/0001-99"}'
```

## 🧪 Executar o Script PySpark
```powershell
python bigData/task.py
```
Saída esperada (exemplo):
```
+-----+---+
| name|age|
+-----+---+
|Alice| 30|
|  Bob| 25|
|Cathy| 27|
|David| 35|
+-----+---+
```

## 🧪 Testes
Atualmente não há testes implementados. Para adicionar testes com `pytest`:
```powershell
pip install pytest pytest-django
pytest
```
Configuração mínima em `pytest.ini` (exemplo futuro):
```ini
[pytest]
DJANGO_SETTINGS_MODULE = mysite.settings
```

## 📌 Boas Práticas Futuras
- Criar modelos em `bigData/models.py`.
- Adicionar rotas em `mysite/urls.py` e views em `bigData/views.py`.
- Introduzir logs estruturados.
- Usar um arquivo `.env` para `SECRET_KEY` em produção.
- Fixar versões exatas em um `requirements.lock` com `pip freeze > requirements.lock`.

### Melhoria sugerida (API)
- Incluir o campo `id` no `EmpresaSerializer` para facilitar testes de endpoints de detalhe. Bastaria alterar `fields = ["id", "nome", "cnpj"]`.

## ♻️ Atualizar Dependências
Para atualizar versões (cautela):
```powershell
pip install -U Django pyspark
pip freeze > requirements.lock
```

## � Comandos de Management úteis

1) Importar empresas a partir de .zip com arquivos .json (`bigData/management/commands/import_empresas_zip.py`):

Formato esperado: objetos contendo pelo menos `nome` e `cnpj`. O comando normaliza o CNPJ e faz upsert por CNPJ.

```powershell
python manage.py import_empresas_zip ".\data\empresas.zip"
```

2) Pipeline Spark para RAW/CURATED em PostgreSQL (`bigData/management/commands/import_spark.py`):

Requer Java e o driver JDBC do PostgreSQL em `jars/postgresql-42.7.3.jar`.

```powershell
# Exemplo mínimo (usa caminho default em data/cnpjs_sample.zip se existir)
python manage.py import_spark --mode overwrite

# Ajustes comuns
# python manage.py import_spark --input ".\data\cnpjs.zip" --multiline --schema public --raw-table opencnpj_raw_json --out-table empresas_curated
```

Notas:
- Se necessário, baixe o driver JDBC e salve em `jars/postgresql-42.7.3.jar`.
- Configure o PostgreSQL acessível conforme os parâmetros do comando.

## �🤝 Contribuição
1. Fork
2. Criar branch: `git checkout -b feature/minha-mudanca`
3. Commit: `git commit -m "feat: descrição"`
4. Push: `git push origin feature/minha-mudanca`
5. Abrir Pull Request

## 🧹 Limpeza / Reset Local
```powershell
# Remover virtualenv
Remove-Item -Recurse -Force .\.venv
# Recriar
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## 📄 Licença
Projeto acadêmico. Ajuste este texto se desejar adicionar uma licença específica (MIT, Apache 2.0, etc.).

---
Se algo não funcionar ou você quiser expandir o escopo (ex.: filtros de busca na API, autenticação, ou processamento maior com Spark), abra uma issue. Bom estudo! 🚀

