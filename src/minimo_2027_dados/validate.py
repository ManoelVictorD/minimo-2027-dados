"""Validação de qualidade do snapshot: dado ruim reprova, nunca some.

Regras: parâmetro obrigatório presente uma única vez, valor inteiro
positivo, fonte e data da fonte preenchidas em toda linha, piso de
2027 maior que o de 2026, benefícios no piso sem passar do total,
regra de grupo conhecida e quantidade positiva quando declarada.
Quantidade vazia significa "não publicada na fonte", nunca zero.
"""

from __future__ import annotations

from datetime import date

OBRIGATORIOS = {
    "minimo_2026_centavos",
    "minimo_2027_centavos",
    "minimo_2027_ploa_centavos",
    "beneficios_total",
    "beneficios_no_piso",
    "beneficios_acima_piso",
    "mei_aliquota_bp",
    "bpc_renda_per_capita_bp",
    "abono_limite_2027_centavos",
    "pagamentos_base",
    "pagamentos_com_decimo",
}
REGRAS = {"piso", "bpc_renda", "mei", "acima_piso"}
TIPOS = {"publicado", "regra", "premissa"}


def _inteiro(valor: str, campo: str) -> int:
    try:
        return int((valor or "").strip())
    except ValueError as exc:
        raise ValueError(f"{campo}: valor não inteiro {valor!r}") from exc


def validar_parametros(linhas: list[dict[str, str]]) -> dict[str, int]:
    """Valida parâmetros e devolve o mapa chave para inteiro."""
    if not linhas:
        raise ValueError("snapshot de parâmetros vazio")
    valores: dict[str, int] = {}
    for linha in linhas:
        chave = (linha.get("chave") or "").strip()
        if not chave:
            raise ValueError("parâmetro sem chave")
        if chave in valores:
            raise ValueError(f"parâmetro duplicado no snapshot: {chave}")
        valor = _inteiro(linha.get("valor", ""), chave)
        if valor <= 0:
            raise ValueError(f"{chave}: valor precisa ser positivo")
        if not (linha.get("fonte") or "").strip():
            raise ValueError(f"{chave}: fonte vazia, premissa escondida não entra")
        try:
            date.fromisoformat((linha.get("data_fonte") or "").strip())
        except ValueError as exc:
            raise ValueError(f"{chave}: data da fonte inválida") from exc
        if (linha.get("tipo") or "").strip() not in TIPOS:
            raise ValueError(f"{chave}: tipo desconhecido {linha.get('tipo')!r}")
        valores[chave] = valor
    faltando = OBRIGATORIOS - set(valores)
    if faltando:
        raise ValueError(f"parâmetros obrigatórios ausentes: {sorted(faltando)}")
    if valores["minimo_2027_centavos"] <= valores["minimo_2026_centavos"]:
        raise ValueError("piso de 2027 precisa ser maior que o de 2026")
    if valores["beneficios_no_piso"] > valores["beneficios_total"]:
        raise ValueError("benefícios no piso acima do total publicado")
    if valores["pagamentos_com_decimo"] != valores["pagamentos_base"] + 1:
        raise ValueError("cenário com décimo precisa ter um pagamento a mais")
    return valores


def validar_grupos(linhas: list[dict[str, str]]) -> dict[str, int]:
    """Valida grupos; quantidade vazia é ausência declarada, não zero."""
    if not linhas:
        raise ValueError("snapshot de grupos vazio")
    vistos: set[str] = set()
    sem_quantidade = 0
    for linha in linhas:
        grupo = (linha.get("grupo") or "").strip()
        if not grupo:
            raise ValueError("grupo sem nome")
        if grupo in vistos:
            raise ValueError(f"grupo duplicado no snapshot: {grupo}")
        vistos.add(grupo)
        if (linha.get("regra") or "").strip() not in REGRAS:
            raise ValueError(f"{grupo}: regra desconhecida {linha.get('regra')!r}")
        quantidade = (linha.get("quantidade") or "").strip()
        if quantidade:
            if _inteiro(quantidade, grupo) <= 0:
                raise ValueError(f"{grupo}: quantidade precisa ser positiva")
        else:
            sem_quantidade += 1
        if len((linha.get("nota") or "").strip()) < 20:
            raise ValueError(f"{grupo}: nota curta demais para auditar")
    return {"total_grupos": len(linhas), "grupos_sem_quantidade_publicada": sem_quantidade}
