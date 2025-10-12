# app/core/management/commands/import_empresas_zip.py
import json
import zipfile
from pathlib import Path
from django.core.management.base import BaseCommand, CommandError
from bigData.models import Empresa

def normaliza_cnpj(cnpj: str) -> str:
    # remove tudo que não for dígito
    return "".join(ch for ch in cnpj if ch.isdigit())

class Command(BaseCommand):
    help = "Importa empresas a partir de um .zip que contém arquivos .json"

    def add_arguments(self, parser):
        parser.add_argument("zip_path", type=str, help="Caminho para o arquivo .zip")

        parser.add_argument(
            "--upsert",
            action="store_true",
            default=True,
            help="Atualiza se CNPJ já existir (padrão: True)."
        )

    def handle(self, *args, **opts):
        zip_path = Path(opts["zip_path"])
        if not zip_path.exists():
            raise CommandError(f"Arquivo não encontrado: {zip_path}")

        count_new = 0
        count_upd = 0
        with zipfile.ZipFile(zip_path, "r") as zf:
            for name in zf.namelist():
                if not name.lower().endswith(".json"):
                    continue
                with zf.open(name) as f:
                    data = json.load(f)

                registros = data if isinstance(data, list) else [data]
                for item in registros:
                    cnpj = normaliza_cnpj(str(item.get("cnpj", "")))
                    nome = (item.get("nome") or "").strip()
                    if not cnpj or not nome:
                        self.stdout.write(self.style.WARNING(
                            f"Pulando registro inválido em {name}: {item}"
                        ))
                        continue

                    obj, created = Empresa.objects.update_or_create(
                        cnpj=cnpj, defaults={"nome": nome}
                    )
                    if created:
                        count_new += 1
                    else:
                        count_upd += 1

        self.stdout.write(self.style.SUCCESS(
            f"Importação concluída — novos: {count_new}, atualizados: {count_upd}"
        ))
