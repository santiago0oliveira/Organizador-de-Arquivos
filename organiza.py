#!/usr/bin/env python3
"""
Organiza arquivos em subpastas de acordo com a extensão.
Onde quer que este arquivo (ou seu .exe) esteja, ele organizará aquela pasta.
"""

import argparse
import shutil
import sys
import time
from pathlib import Path

CATEGORIAS: dict[str, tuple[str, ...]] = {
    "imagens": (
        ".png", ".jpg", ".jpeg", ".gif", ".bmp", ".tiff", ".tif",
        ".ico", ".webp", ".svg", ".heic", ".raw",
    ),
    "documentos": (
        ".doc", ".docx", ".pdf", ".txt", ".rtf", ".odt",
        ".xls", ".xlsx", ".csv", ".ods",
        ".ppt", ".pptx", ".odp",
        ".md", ".json", ".xml",
    ),
    "audio": (
        ".mp3", ".wav", ".ogg", ".m4a", ".aac", ".flac", ".wma",
    ),
    "videos": (
        ".mp4", ".avi", ".mkv", ".mov", ".wmv", ".flv", ".webm", ".m4v",
    ),
    "arquivos_compactados": (
        ".zip", ".rar", ".7z", ".tar", ".gz", ".bz2", ".xz",
    ),
    "executaveis": (
        ".exe", ".msi", ".bat", ".cmd", ".ps1", ".sh",
    ),
    "codigo": (
        ".py", ".js", ".ts", ".html", ".css", ".java", ".c", ".cpp",
        ".h", ".cs", ".go", ".rs", ".php", ".rb",
    ),
}

PASTA_OUTROS = "outros"

def obter_info_local() -> tuple[Path, str]:
    """Descobre a pasta atual e o nome do próprio script/executável."""
    if getattr(sys, 'frozen', False):
        # Rodando como um executável compilado (.exe)
        caminho = Path(sys.executable)
    else:
        # Rodando como um script Python normal (.py)
        caminho = Path(__file__).resolve()
    
    return caminho.parent, caminho.name

def extensao_para_categoria(extensao: str) -> str:
    extensao = extensao.lower()
    for categoria, extensoes in CATEGORIAS.items():
        if extensao in extensoes:
            return categoria
    return PASTA_OUTROS

def destino_unico(destino: Path) -> Path:
    """Evita sobrescrever arquivos com o mesmo nome."""
    if not destino.exists():
        return destino

    stem = destino.stem
    sufixo = destino.suffix
    pasta = destino.parent
    contador = 1

    while True:
        candidato = pasta / f"{stem}_{contador}{sufixo}"
        if not candidato.exists():
            return candidato
        contador += 1

def organizar(pasta_alvo: Path, meu_nome: str, dry_run: bool = False) -> dict[str, int]:
    if not pasta_alvo.is_dir():
        raise NotADirectoryError(f"Pasta não encontrada: {pasta_alvo}")

    pastas_categoria = {*CATEGORIAS.keys(), PASTA_OUTROS}
    estatisticas = {categoria: 0 for categoria in pastas_categoria}
    estatisticas["ignorados"] = 0

    for item in pasta_alvo.iterdir():
        # Ignora pastas e o próprio arquivo executável/script
        if not item.is_file() or item.name == meu_nome:
            estatisticas["ignorados"] += 1
            continue

        categoria = extensao_para_categoria(item.suffix)
        pasta_destino = pasta_alvo / categoria
        destino = pasta_destino / item.name

        if dry_run:
            print(f"[simulação] {item.name} -> {categoria}/")
        else:
            pasta_destino.mkdir(parents=True, exist_ok=True)
            destino_final = destino_unico(destino)
            shutil.move(str(item), str(destino_final))
            if destino_final != destino:
                print(f"Renomeado para evitar conflito: {destino_final.name}")
            print(f"Movido: {item.name} -> {categoria}/")

        estatisticas[categoria] += 1

    return estatisticas

def exibir_resumo(pasta_alvo: Path, estatisticas: dict[str, int], dry_run: bool) -> None:
    modo = "Simulação" if dry_run else "Concluído"
    print(f"\n{modo} — pasta: {pasta_alvo}")
    for categoria, quantidade in sorted(estatisticas.items()):
        if quantidade:
            print(f"  {categoria}: {quantidade}")

def parse_args(pasta_padrao: Path) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Organiza arquivos da pasta atual em subpastas por tipo.",
    )
    parser.add_argument(
        "pasta",
        nargs="?",
        default=str(pasta_padrao),
        help="Pasta a organizar (padrão: o local onde este arquivo está)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Mostra o que seria feito sem mover arquivos",
    )
    parser.add_argument(
        "--intervalo",
        type=int,
        metavar="MINUTOS",
        help="Executa repetidamente a cada N minutos (Ctrl+C para parar)",
    )
    return parser.parse_args()

def main() -> int:
    pasta_base, meu_nome = obter_info_local()
    args = parse_args(pasta_padrao=pasta_base)
    pasta_alvo = Path(args.pasta).expanduser().resolve()

    try:
        if args.intervalo:
            if args.intervalo < 1:
                print("O intervalo deve ser de pelo menos 1 minuto.", file=sys.stderr)
                return 1

            print(
                f"Modo periódico: organizando '{pasta_alvo}' "
                f"a cada {args.intervalo} minuto(s). Pressione Ctrl+C para parar."
            )
            while True:
                stats = organizar(pasta_alvo, meu_nome, dry_run=args.dry_run)
                exibir_resumo(pasta_alvo, stats, args.dry_run)
                time.sleep(args.intervalo * 60)
        else:
            stats = organizar(pasta_alvo, meu_nome, dry_run=args.dry_run)
            exibir_resumo(pasta_alvo, stats, args.dry_run)

    except KeyboardInterrupt:
        print("\nExecução interrompida.")
        return 0
    except (NotADirectoryError, OSError) as erro:
        print(f"Erro: {erro}", file=sys.stderr)
        return 1

    return 0

if __name__ == "__main__":
    raise SystemExit(main())